
from pydantic import BaseModel, EmailStr
from typing import List, Optional

class User(BaseModel):
    email: EmailStr
    password: str

class Meal(BaseModel):
    name: str
    calories: float
    nutrients: dict
    date: str

class PredictionResult(BaseModel):
    food_name: str
    calories: float
    nutrients: dict
