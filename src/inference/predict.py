import sys
import os
from ultralytics import YOLO
from PIL import Image
from pathlib import Path

# Agregar el directorio raíz al path para importar
# módulos de app
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

def validate_image_file(file_path) -> str:
    """Valida que el archivo de imagen exista y sea del tipo correcto."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Archivo no encontrado: {file_path}")
    
    extension = Path(file_path).suffix.lower()
    if extension not in ['.png', '.jpg', '.jpeg']:
        raise ValueError(f"Tipo de archivo inválido: {extension}. Solo se permiten .png y .jpg.")
    
    return file_path


def load_model(weights_path: str = 'weights/best.pt') -> YOLO:
    return YOLO(weights_path)


def get_model_and_img(image_path):
    image_1 = Image.open(image_path)
    model = load_model()
    
    return model, image_1

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python infer.py <ruta_imagen1>")
        sys.exit(1)
    
    try:
        image_path_a = validate_image_file(sys.argv[1])

        model, img_a = get_model_and_img(image_path_a)
        
        print(f"Imagen cargada exitosamente: {image_path_a}")
        
    except (FileNotFoundError, ValueError) as error:
        print(f"Error cargando imágenes: {error}")
        sys.exit(1)
    
    try:
        # Realizar predicción
        gesture_mapping = {0: 'Papel', 1: 'Piedra', 2: 'Tijeras'}
        result = model.predict(img_a, imgsz=640, conf=0.001)[0]
        
        if len(result.boxes) == 0:
            print("No se detectó ningún gesto con suficiente confianza")
        else:
            gesture_class = int(result.boxes.cls[0])
            gesture_confidence = float(result.boxes.conf[0])
            gesture_name = gesture_mapping[gesture_class]
            
            print(f"Predicción: {gesture_name}, Confianza: {gesture_confidence:.2f}")

    except Exception as e:
        print(f"Error durante la inferencia: {e}")
        sys.exit(1)
