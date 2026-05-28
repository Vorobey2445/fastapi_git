from pydantic import BaseModel, ConfigDict, Field


class RecipeCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Название рецепта",
        examples=["Борщ"],
    )
    cooking_time: int = Field(
        ...,
        gt=0,
        description="Время готовки в минутах",
        examples=[90],
    )
    ingredients: str = Field(
        ...,
        min_length=1,
        description="Список ингредиентов в текстовом виде",
        examples=["Свёкла, капуста, картофель, мясо"],
    )
    description: str = Field(
        ...,
        min_length=1,
        description="Описание процесса приготовления",
        examples=["Подготовить овощи, сварить бульон, добавить ингредиенты."],
    )


class RecipeListItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int = Field(..., description="Уникальный ID рецепта", examples=[1])
    title: str = Field(..., description="Название рецепта", examples=["Борщ"])
    views_count: int = Field(
        ..., description="Количество просмотров рецепта", examples=[5]
    )
    cooking_time: int = Field(..., description="Время готовки в минутах", examples=[90])


class RecipeDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int = Field(..., description="Уникальный ID рецепта", examples=[1])
    title: str = Field(..., description="Название рецепта", examples=["Борщ"])
    cooking_time: int = Field(..., description="Время готовки в минутах", examples=[90])
    ingredients: str = Field(
        ...,
        description="Список ингредиентов",
        examples=["Свёкла, капуста, картофель, мясо"],
    )
    description: str = Field(
        ...,
        description="Описание приготовления",
        examples=["Сварить бульон и добавить овощи."],
    )
    views_count: int = Field(
        ..., description="Количество просмотров рецепта", examples=[1]
    )
