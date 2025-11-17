from fastapi.testclient import TestClient
from src.app import app

test_client = TestClient(app)

def test_play_endpoint():
    with open("tests/test_images/piedra.jpg", "rb") as img_a, \
        open("tests/test_images/tijeras.jpg", "rb") as img_b:
        response = test_client.post(
            "/play",
            files={
                "player_a": ("piedra.jpg", img_a, "image/jpeg"),
                "player_b": ("tijeras.jpg", img_b, "image/jpeg"),
            },
        )
    assert response.status_code == 200
    data = response.json()
    