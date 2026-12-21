"""Cricket Predictor starter template.

Estimates the chasing team's win probability in a T20 chase.
The weights are hand-calibrated for learning purposes; replace them
with a model trained on real ball-by-ball data for a serious version.
This is not betting advice.
"""

import math


def win_probability(target: int, score: int, wickets_lost: int,
                    balls_remaining: int) -> float:
    """Return the chasing team's win probability, between 0 and 1."""
    if score >= target:
        return 1.0
    if wickets_lost >= 10 or balls_remaining <= 0:
        return 0.0

    runs_needed = target - score
    wickets_in_hand = 10 - wickets_lost
    required_run_rate = runs_needed / (balls_remaining / 6)

    # Hand-calibrated logistic score. Tune these weights, or replace
    # this whole function with a trained scikit-learn model.
    z = (
        0.9
        - 0.55 * (required_run_rate - 8.0)
        + 0.35 * (wickets_in_hand - 5)
        - 0.012 * runs_needed
        + 0.004 * balls_remaining
    )
    return 1 / (1 + math.exp(-z))


if __name__ == "__main__":
    # Example: need 49 from 36 balls with 6 wickets in hand.
    p = win_probability(target=181, score=132, wickets_lost=4,
                        balls_remaining=36)
    print(f"Chasing team win probability: {p:.1%}")
