import pytest
from num_series import random_series, sine_series, trend_series

def test_length_and_seed_reproducible():
    a = random_series(10, seed=1)
    b = random_series(10, seed=1)
    assert a == b
    assert len(a) == 10

@pytest.mark.parametrize("n", [0, -1, 2.5])
def test_invalid_n(n):
    with pytest.raises(ValueError):
        random_series(n)

def test_low_high():
    with pytest.raises(ValueError):
        random_series(5, low=5, high=1)

def test_sine_and_trend_length():
    assert len(sine_series(15, seed=1)) == 15
    assert len(trend_series(15, seed=1)) == 15