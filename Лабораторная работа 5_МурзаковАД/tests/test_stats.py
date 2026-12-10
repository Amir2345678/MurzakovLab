import pytest
from num_series import mean, median, spread, summarize

def test_basic():
    d = [1, 2, 3, 4]
    assert mean(d) == 2.5
    assert median(d) == 2.5
    assert spread(d) == 3

def test_median_odd():
    assert median([3, 1, 2]) == 2

def test_empty():
    with pytest.raises(ValueError):
        mean([])

def test_summarize_keys():
    s = summarize([1, 2, 3])
    assert set(s) == {"count", "mean", "median", "spread", "min", "max"}