from fastapi import FastAPI
from app.routes import auth, meals, stats, ai

app = FastAPI(title="Nutrition AI App")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(meals.router, tags=["Meals"])
app.include_router(stats.router, tags=["Stats"])
app.include_router(ai.router, tags=["AI"])
