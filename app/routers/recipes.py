from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_session
from app.schemas import RecipeCreate, RecipeDetail, RecipeListItem
from app.services import recipes as recipes_service

router = APIRouter(prefix="/recipes")


@router.get(
    "",
    response_model=list[RecipeListItem],
    summary="Получить список рецептов",
    description="Возвращает рецепты, отсортированные по просмотрам и времени готовки.",
)
async def get_recipes(session: AsyncSession = Depends(get_session)):
    return await recipes_service.get_recipes_list(session)


@router.get(
    "/{recipe_id}",
    response_model=RecipeDetail,
    summary="Получить детальную информацию о рецепте",
    description="Возвращает полную информацию о рецепте.",
)
async def get_recipe(recipe_id: int, session: AsyncSession = Depends(get_session)):
    recipe = await recipes_service.get_recipe_detail(session, recipe_id)
    if recipe is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Рецепт не найден",
        )
    return recipe


@router.post(
    "",
    response_model=RecipeDetail,
    status_code=status.HTTP_201_CREATED,
    summary="Создать новый рецепт",
    description="Создаёт новый рецепт и возвращает сохранённые данные.",
)
async def create_recipe(
    recipe_data: RecipeCreate,
    session: AsyncSession = Depends(get_session),
):
    return await recipes_service.create_new_recipe(session, recipe_data)
