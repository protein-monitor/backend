from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    name: str
    age: int
    weight_kg: float
    height_cm: int
    protein_target_g: int | None = None

class MealCreate(BaseModel):
    text: str = Field(min_length=1, max_length=300)
