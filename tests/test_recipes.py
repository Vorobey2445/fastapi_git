import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from app.database.base import Base
from app.database.session import engine
from app.main import app


@pytest_asyncio.fixture(autouse=True)
async def prepare_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as test_client:
        yield test_client


async def create_recipe(client: AsyncClient, title: str, cooking_time: int):
    response = await client.post(
        "/recipes",
        json={
            "title": title,
            "cooking_time": cooking_time,
            "ingredients": "Ингредиенты для теста",
            "description": "Описание приготовления для теста",
        },
    )
    assert response.status_code == 201
    return response.json()


@pytest.mark.asyncio
async def test_create_recipe(client):
    recipe = await create_recipe(client, "Борщ", 90)
    assert recipe["id"] == 1
    assert recipe["title"] == "Борщ"
    assert recipe["cooking_time"] == 90
    assert recipe["views_count"] == 0


@pytest.mark.asyncio
async def test_get_recipes_list(client):
    await create_recipe(client, "Борщ", 90)
    await create_recipe(client, "Омлет", 15)
    response = await client.get("/recipes")
    assert response.status_code == 200
    recipes = response.json()
    assert len(recipes) == 2
    assert recipes[0]["title"] == "Омлет"
    assert recipes[1]["title"] == "Борщ"


@pytest.mark.asyncio
async def test_get_recipe_detail_and_increase_views(client):
    recipe = await create_recipe(client, "Суп", 45)
    first_response = await client.get(f"/recipes/{recipe['id']}")
    second_response = await client.get(f"/recipes/{recipe['id']}")
    assert first_response.status_code == 200
    assert second_response.status_code == 200
    assert first_response.json()["views_count"] == 1
    assert second_response.json()["views_count"] == 2


@pytest.mark.asyncio
async def test_get_recipe_not_found(client):
    response = await client.get("/recipes/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Рецепт не найден"


@pytest.mark.asyncio
async def test_recipes_sorting_by_views_and_cooking_time(client):
    slow_popular = await create_recipe(client, "Популярный долгий рецепт", 60)
    fast_popular = await create_recipe(client, "Популярный быстрый рецепт", 20)
    usual_recipe = await create_recipe(client, "Обычный рецепт", 10)
    await client.get(f"/recipes/{slow_popular['id']}")
    await client.get(f"/recipes/{slow_popular['id']}")
    await client.get(f"/recipes/{fast_popular['id']}")
    await client.get(f"/recipes/{fast_popular['id']}")
    await client.get(f"/recipes/{usual_recipe['id']}")
    response = await client.get("/recipes")
    assert response.status_code == 200
    recipes = response.json()
    titles = [recipe["title"] for recipe in recipes]
    assert titles == [
        "Популярный быстрый рецепт",
        "Популярный долгий рецепт",
        "Обычный рецепт",
    ]
