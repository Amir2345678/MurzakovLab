"""Пакет алгоритмической обработки числовых рядов."""
from .generator import random_series, sine_series, trend_series, ar1_series
from .stats import mean, median, spread, summarize, autocorrelation_lag1
from .moving_average import (
    simple_moving_average,
    centered_moving_average,
    exponential_moving_average,
    benchmark_moving_average,
)
from .deque_average import (
    simple_moving_average_deque,
    centered_moving_average_deque,
    exponential_moving_average_deque,
)
from .io_json import save_series_json, load_series_json
from .io_file import load_series_txt, load_series_csv, load_series_auto

__all__ = [
    "random_series", "sine_series", "trend_series", "ar1_series",
    "mean", "median", "spread", "summarize", "autocorrelation_lag1",
    "simple_moving_average", "centered_moving_average",
    "exponential_moving_average", "benchmark_moving_average",
    "simple_moving_average_deque", "centered_moving_average_deque",
    "exponential_moving_average_deque",
    "save_series_json", "load_series_json",
    "load_series_txt", "load_series_csv", "load_series_auto",
]

__version__ = "1.0.0"