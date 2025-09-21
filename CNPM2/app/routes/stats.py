
from fastapi import APIRouter
from app.config import db

router = APIRouter()

@router.get("/stats/summary")
def summary():
    meals = list(db.meals.find({}, {"_id": 0}))
    total_calories = sum(m["calories"] for m in meals)
    return {"total_calories": total_calories, "total_meals": len(meals)}
