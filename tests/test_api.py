from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from PIL import Image
from io import BytesIO

from app.utils import determine_winner, reason_mapper, convert_bytes_to_image

def test_determine_winner_player_a_wins():
    result, reason = determine_winner('Piedra', 'Tijeras')
    assert result == 'Jugador A gana'
    assert 'Piedra' in reason and 'vence' in reason

def test_determine_winner_player_b_wins():
    result, reason = determine_winner('Tijeras', 'Piedra')
    assert result == 'Jugador B gana'
    assert 'Piedra' in reason and 'vence' in reason

def test_determine_winner_tie():
    result, reason = determine_winner('Papel', 'Papel')
    assert result == 'Empate'
    assert reason == 'Ambos jugadores eligieron lo mismo.'

def test_determine_winner_undecided_gesture():
    result, reason = determine_winner('undecided', 'Piedra')
    assert result == 'Sin ganador'
    assert 'no pudo identificarse' in reason

def test_determine_winner_multiple_gesture():
    result, reason = determine_winner('Piedra', 'multiple')
    assert result == 'Sin ganador'
    assert 'ambiguo' in reason

def test_reason_mapper_winner():
    reason = reason_mapper('Piedra')
    assert 'Piedra' in reason and 'vence' in reason

def test_reason_mapper_tie():
    reason = reason_mapper('Empate')
    assert reason == 'Ambos jugadores eligieron lo mismo.'

def test_convert_bytes_to_image():
    test_image = Image.new('RGB', (100, 100), color='red')
    image_bytes_io = BytesIO()
    test_image.save(image_bytes_io, format='PNG')
    image_bytes = image_bytes_io.getvalue()
    
    converted_image = convert_bytes_to_image(image_bytes)
    assert isinstance(converted_image, Image.Image)
    assert converted_image.size == (100, 100)
