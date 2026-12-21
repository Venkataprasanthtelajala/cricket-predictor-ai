# Cricket Predictor AI

An AI/ML project that estimates the chasing team's win probability during a live T20 cricket chase.

## Problem
During a T20 chase, fans want to know: **who is winning right now, and how does every ball change it?**

## What I built
- Python prediction logic using target, current score, wickets lost and balls remaining
- Ball-by-ball win probability updates
- Monte Carlo simulation approach in the playable web version (2,000 simulated chases)
- FastAPI service exposing the predictor as a `/predict` API
- Used the predictions for live cricket content on @winprobcricket

## Tech
Python, FastAPI, Pydantic, logistic-style scoring, Monte Carlo simulation

## Run locally
```bash
pip install -r requirements.txt
python predictor.py
uvicorn app:app --reload
```
Then open `http://127.0.0.1:8000/docs` and try `POST /predict`.

Example input:
```json
{"target": 181, "score": 132, "wickets_lost": 4, "balls_remaining": 36}
```

## Note
The current model is hand-calibrated for learning and content. The next milestone is training on real ball-by-ball data with scikit-learn and validating accuracy. This is not betting advice.

## Author
Telajala Venkata Prasanth — Hyderabad, India
