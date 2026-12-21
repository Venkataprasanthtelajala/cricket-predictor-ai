"""FastAPI service for Cricket Predictor AI."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from predictor import win_probability

app = FastAPI(title="Cricket Predictor AI")


class ChaseState(BaseModel):
    target: int = Field(gt=0)
    score: int = Field(ge=0)
    wickets_lost: int = Field(ge=0, le=10)
    balls_remaining: int = Field(ge=0, le=120)


@app.get("/")
def health():
    return {"status": "ok", "project": "Cricket Predictor AI"}


@app.post("/predict")
def predict(state: ChaseState):
    probability = win_probability(
        target=state.target,
        score=state.score,
        wickets_lost=state.wickets_lost,
        balls_remaining=state.balls_remaining,
    )
    return {
        "chasing_team_win_probability": round(probability, 4),
        "chasing_team_win_percent": round(probability * 100, 1),
        "runs_needed": max(state.target - state.score, 0),
        "balls_remaining": state.balls_remaining,
        "wickets_in_hand": 10 - state.wickets_lost,
    }
