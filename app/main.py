from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.connection import connect_database, disconnect_database
from app.routers.recipes import router as recipes_router


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    await connect_database()
    yield
    await disconnect_database()


def create_app() -> FastAPI:
    app = FastAPI(
        title="Кулинарная книга API",
        description="Асинхронный API для хранения и просмотра рецептов.",
        lifespan=lifespan,
    )

    @app.get(
        "/",
        summary="Проверить запуск приложения",
        description="Технический endpoint, который показывает, что API работает.",
    )
    async def root() -> dict[str, str]:
        return {"message": "Кулинарная книга API работает"}

    app.include_router(recipes_router, tags=["Рецепты"])
    return app


app = create_app()
