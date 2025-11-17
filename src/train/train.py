from ultralytics import YOLO
import torch
from pathlib import Path

# Directorio para guardar los pesos entrenados
train_directory = Path(__file__).parent
weights_directory = train_directory.parent.parent / 'weights'
weights_directory.mkdir(exist_ok=True)

# Cargar y entrenar modelo YOLOv8s
# Nota: Se usa small por falta de recursos computacionales
model = YOLO('yolov8s.pt')  
device = 0 if torch.cuda.is_available() else 'cpu'
model.train(data=f'{train_directory}/data.yaml',
            epochs=5, # Aumentar en producción
            imgsz=640,
            device=device
)

# Guarda los mejores pesos en weights/best.pt
model.save(str(weights_directory / 'best.pt'))
