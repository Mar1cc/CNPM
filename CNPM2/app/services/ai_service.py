from app.models import PredictionResult

# ⚠️ Đây chỉ là mock. Thực tế sẽ load model AI (YOLO, ViT, ResNet, v.v.)
def predict_food(file) -> PredictionResult:
    # Ví dụ giả định nhận diện "Phở Bò"
    return PredictionResult(
        food_name="Phở Bò",
        calories=400,
        nutrients={"carbs": 50, "protein": 25, "fat": 10}
    )
