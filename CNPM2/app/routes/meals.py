from fastapi import APIRouter, Depends
from app.config import db
from app.models import Meal
from typing import List

router = APIRouter()

@router.post("/meals")
def add_meal(meal: Meal):
    db.meals.insert_one(meal.dict())
    return {"msg": "Meal added"}

@router.get("/meals", response_model=List[Meal])
def get_meals():
    return list(db.meals.find({}, {"_id": 0}))
