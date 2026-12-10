import pytest
from num_series import (
    simple_moving_average, centered_moving_average, exponential_moving_average,
)

def test_sma_control_point():
    assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]

def test_sma_window_too_big():
    with pytest.raises(ValueError):
        simple_moving_average([1, 2], 3)

def test_cma_even_window():
    with pytest.raises(ValueError):
        centered_moving_average([1, 2, 3, 4], 2)

def test_ema():
    assert exponential_moving_average([1, 2, 3], 0.5) == [1.0, 1.5, 2.25]

def test_ema_alpha():
    with pytest.raises(ValueError):
        exponential_moving_average([1, 2], 0)