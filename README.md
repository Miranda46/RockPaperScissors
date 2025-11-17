# Servidor de Piedra, Papel o tijera

## Colaboradores
* Felipe Miranda (miranda46)


## Clonar el repositorio
Para clonar este repositorio, ejecuta el siguiente comando en tu terminal:

```bash
git clone https://github.com/Miranda46/RockPaperScissors
```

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
uv run src/inference/infer.py <path/a/tu/imagen>
```

ejemplo:
```bash
uv run src/inference/infer.py tests/assets/scissors.png
```

## Despliegue:
Para desplegar el modelo, rectifica que ya tengas
tus tensores best.pt dentro de la carpeta weights. Si no,
recuerda entrenar anteriormente el modelo.

Usando el archivo .env podrás configurar:
* `THRESHOLD`: el umbral de confianza del modelo (por defecto este es 0.4).
* `API_PORT`: Puerto para correr la API

Construye el servicio
```bash
sudo docker compose build
```

Corre el servicio (la flag -d para correr en segundo plano)
```bash
sudo docker compose up -d 
```
