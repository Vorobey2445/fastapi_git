from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import Recipe
from app.schemas import RecipeCreate


async def get_recipes(session: AsyncSession) -> list[Recipe]:
    query = select(Recipe).order_by(
        Recipe.views_count.desc(), Recipe.cooking_time.asc()
    )
    result = await session.execute(query)
    return list(result.scalars().all())


async def get_recipe_by_id(session: AsyncSession, recipe_id: int) -> Recipe | None:
    return await session.get(Recipe, recipe_id)


async def create_recipe(session: AsyncSession, recipe_data: RecipeCreate) -> Recipe:
    recipe = Recipe(**recipe_data.model_dump())
    session.add(recipe)
    await session.commit()
    await session.refresh(recipe)
    return recipe


async def increase_recipe_views(session: AsyncSession, recipe: Recipe) -> Recipe:
    recipe.views_count += 1
    await session.commit()
    await session.refresh(recipe)
    return recipe
