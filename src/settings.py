import os
from dotenv import load_dotenv

load_dotenv()
# Umbral de confianza para las predicciones
THRESHOLD = os.getenv('THRESHOLD', 0.4)

# Mapeo de clases para los gestos
class_map = {0: 'Papel', 1: 'Piedra', 2: 'Tijeras'}

# REGLAS DEL JUEGO
rules = {
        'Piedra': 'Tijeras',  # Piedra gana a Tijeras
        'Papel': 'Piedra',    # Papel gana a Piedra
        'Tijeras': 'Papel'    # Tijeras gana a Papel
}