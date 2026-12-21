from predictor import win_probability


def test_target_reached():
    assert win_probability(181, 181, 4, 10) == 1.0


def test_all_out():
    assert win_probability(181, 150, 10, 12) == 0.0


def test_probability_between_zero_and_one():
    p = win_probability(181, 132, 4, 36)
    assert 0 < p < 1
