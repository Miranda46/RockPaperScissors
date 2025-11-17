from ultralytics import YOLO
from app.utils import convert_bytes_to_image
import settings

def has_multiple_high_confidence_predictions(results, threshold: float) -> bool:
    """Determinar si hay múltiples predicciones por encima del umbral."""
    if not results or not results[0].boxes:
        return False
    
    high_confidence_count = sum(
        1 for conf in results[0].boxes.conf if conf >= threshold
    )
    return high_confidence_count > 1

def get_model(weights_path: str) -> YOLO:
    """Carga el modelo YOLOv8 con los pesos especificados."""
    return YOLO(weights_path, verbose=True)

def predict_rps(model: YOLO, image_bytes: bytes) -> tuple[str, float]:
    """Predecir piedra, papel o tijera en una imagen dada."""
    image = convert_bytes_to_image(image_bytes)
    results = model.predict(source=image, imgsz=640, conf=0.01, verbose=True)
    
    # Sin detecciones
    if not results or not results[0].boxes:
        return 'undecided', 0.0
    
    # Gesto predicho, confianza y umbral de confianza
    class_id = int(results[0].boxes.cls[0])
    confidence_score = results[0].boxes.conf[0]
    threshold = settings.THRESHOLD
    
    # En caso de tener múltiples predicciones con alta confianza
    # Notificar como 'indeciso'
    if has_multiple_high_confidence_predictions(results, threshold):
        return 'multiple', 0.0
    
    # En caso de tener una confianza baja
    # No tomar la predicción
    if confidence_score < threshold:
        return 'undecided', confidence_score

    class_map = settings.class_map
    return class_map.get(class_id, 'undecided'), float(confidence_score)