from pydantic import BaseModel

class PlayerResult(BaseModel):
    prediction: str
    confidence: float

class PlayResponse(BaseModel):
    player_a: PlayerResult
    player_b: PlayerResult
    winner: str
    reason: str