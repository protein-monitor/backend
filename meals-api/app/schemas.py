from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    age: int
    weight_kg: float
    height_cm: int
    protein_target_g: int | None = None
