from fastapi import APIRouter, UploadFile, File
from app.models import PredictionResult
from app.services.ai_service import predict_food

router = APIRouter()

@router.post("/ai/recognize", response_model=PredictionResult)
async def recognize_food(file: UploadFile = File(...)):
    return predict_food(file)
