from app.database.base import Base
from app.database.models import Recipe
from app.database.session import engine

REGISTERED_MODELS = (Recipe,)


async def connect_database() -> None:
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


async def disconnect_database() -> None:
    await engine.dispose()
