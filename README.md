# Servidor de Piedra, Papel o tijera

## Colaboradores
* Felipe Miranda (miranda46)


## Estructura del Proyecto

```
rock-paper-scissors-eval/
├── data/                    # Datos de entrenamiento y validación (imágenes y etiquetas)
├── src/
│   ├── app/                # Aplicación API
│   │   ├── main.py        # Punto de entrada de la API (endpoints y configuración)
│   │   ├── model.py       # Carga y gestión del modelo YOLO
│   │   └── utils.py       # Funciones auxiliares para procesamiento
│   ├── train/             # Módulo de entrenamiento
│   │   ├── train.py       # Script para entrenar el modelo YOLOv8
│   │   └── data.yaml      # Configuración de dataset (clases y rutas)
│   └── inference/         # Módulo de inferencia
│       └── predict.py     # Script para realizar predicciones locales
├── weights/
│   └── best.pt           # Pesos del modelo entrenado
├── Dockerfile            # Configuración para contenedor Docker
├── requirements.txt      # Dependencias del proyecto
├── README.md            # Documentación del proyecto
└── tests/
    └── test_api.py      # Pruebas unitarias de la API
```

## Clonar el repositorio
Para clonar este repositorio, ejecuta el siguiente comando en tu terminal:

```bash
git clone https://github.com/Miranda46/RockPaperScissors
```

## Obtener datos
Para entrenar YOLOv8, los datos deben estar organizados de la siguiente manera:

```
data/
├── test/
├── train/
└── valid/
```
(16-10-2025) Puedes descargar el dataset desde [Roboflow Universe](https://universe.roboflow.com/roboflow-58fyf/rock-paper-scissors-sxsw).

## Instalar
Para instalar `uv`, ejecuta el siguiente comando en tu terminal:

```bash
pip install uv
```

Instala las dependencias:
```bash
uv sync
```

## Entrenamiento:
Para entrenar el modelo usando YOLOv8, debes entrar
a src/train/train.py y modificar los parámetros de entrenamiento,
en caso de ser necesario.

Cuando se esté listo para entrenar, corre el siguiente comando (ajustando la dirección a train.py):
```bash
uv run python3 src/train/train.py
```
## Probar:
Para prbar el modelo, rectifica que ya tengas
tus tensores best.pt dentro de la carpeta weights. Si no,
recuerda entrenar anteriormente el modelo.

Corre el comando
```bash
uv run src/inference/predict.py <path/a/tu/imagen>
```

ejemplo:
```bash
uv run src/inference/predict.py tests/assets/scissors.png
```

## Despliegue:
Para desplegar el modelo, rectifica que ya tengas
tus tensores best.pt dentro de la carpeta weights. Si no,
recuerda entrenar anteriormente el modelo.

Usando el archivo .env podrás configurar:
* `THRESHOLD`: el umbral de confianza del modelo (por defecto este es 0.4).
* `API_PORT`: Puerto para correr la API

Construye el servicio (este proceso puede tomar un rato)
```bash
sudo docker compose build
```

Corre el servicio (la flag -d para correr en segundo plano)
```bash
sudo docker compose up -d 
```

### API Endpoints

#### `/play`
**Método:** `POST`

**Descripción:** Recibe dos imágenes (una por cada jugador) que muestran gestos de piedra, papel o tijera, predice el gesto en cada imagen usando un modelo YOLOv8, determina el ganador y retorna los resultados.

**Parámetros de entrada:**
- `player_a`: Archivo de imagen (multipart/form-data)
- `player_b`: Archivo de imagen (multipart/form-data)

## Tests
Para correr tests usa 

```bash
pytest tests/test_api.py -v
```
