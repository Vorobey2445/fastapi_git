from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import Recipe
from app.repositories import recipes as recipes_repository
from app.schemas import RecipeCreate


async def get_recipes_list(session: AsyncSession) -> list[Recipe]:
    return await recipes_repository.get_recipes(session)


async def get_recipe_detail(session: AsyncSession, recipe_id: int):
    recipe = await recipes_repository.get_recipe_by_id(session, recipe_id)
    if recipe is None:
        return None
    return await recipes_repository.increase_recipe_views(session, recipe)


async def create_new_recipe(session: AsyncSession, recipe_data: RecipeCreate) -> Recipe:
    return await recipes_repository.create_recipe(session, recipe_data)
