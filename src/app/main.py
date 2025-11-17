from fastapi import FastAPI, File, UploadFile
from app.model import get_model, predict_rps
from app.utils import determine_winner
from app.schemas import PlayResponse, PlayerResult
import os

# Cargar YOLOv8 en memoria e iniciar server
model_path = 'weights/best.pt'

if not os.path.exists(model_path):
    raise RuntimeError(f"No se encontró el modelo en la ruta '{model_path}'. Por favor verifique que el archivo existe.")

model = get_model(model_path)
app = FastAPI()

@app.post("/play")
async def play(
        player_a: UploadFile = File(...),
        player_b: UploadFile = File(...)
    ):
    # Leer imágenes
    img_a = await player_a.read()
    img_b = await player_b.read()
    # Predecir gestos
    gesture_a = predict_rps(model, img_a) 
    gesture_b = predict_rps(model, img_b)
    # Determinar ganador
    gesture_a_prediction, gesture_a_confidence = gesture_a
    gesture_b_prediction, gesture_b_confidence = gesture_b
    winner, reason = determine_winner(gesture_a_prediction, gesture_b_prediction)

    return PlayResponse(
        player_a=PlayerResult(prediction=gesture_a_prediction, confidence=gesture_a_confidence),
        player_b=PlayerResult(prediction=gesture_b_prediction, confidence=gesture_b_confidence),
        winner=winner,
        reason=reason
    )
