from PIL import Image
from io import BytesIO
import settings

# Importar las reglas del juego
rules = settings.rules

def reason_mapper(winner_gesture):
    """Mapea el ganador a la razón correspondiente."""
    if winner_gesture == 'Empate':
        return 'Ambos jugadores eligieron lo mismo.'
    else: 
        return f"{winner_gesture.title()} vence a {rules[winner_gesture].title}."
        
def determine_winner(gesture_a, gesture_b) -> tuple[str, str]:
    """
    Determina el ganador entre dos gestos de 'piedra',
    'papel' o 'tijera'.
    """
    if gesture_a == "undecided" or gesture_b == "undecided":
        return 'Sin ganador', 'Al menos uno de los gestos no pudo identificarse.'
    elif gesture_a == "multiple" or gesture_b == "multiple":
        return 'Sin ganador', 'Al menos uno de los gestos fue ambiguo.'
    elif gesture_a == gesture_b:
        return 'Empate', reason_mapper('Empate')
    elif rules[gesture_a] == gesture_b:
        return 'Jugador A gana', reason_mapper(gesture_a)
    else:
        return 'Jugador B gana', reason_mapper(gesture_b)
    
def convert_bytes_to_image(image_bytes):
    """Convierte bytes de imagen a un formato adecuado para la predicción."""
    return Image.open(BytesIO(image_bytes))