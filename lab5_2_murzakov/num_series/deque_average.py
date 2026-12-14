"""Скользящие средние на базе collections.deque."""
from __future__ import annotations

from collections import deque
from typing import List, Sequence


def _check_window(window: int, n: int) -> None:
    if not isinstance(window, int) or isinstance(window, bool):
        raise ValueError(f"window должно быть целым (получено: {window!r})")
    if window < 1:
        raise ValueError(f"window должно быть >= 1 (получено: {window})")
    if window > n:
        raise ValueError(
            f"window ({window}) не может быть больше длины ряда ({n})"
        )


def simple_moving_average_deque(data: Sequence[float], window: int) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст: расчёт SMA невозможен")
    _check_window(window, len(data))

    q = deque(maxlen=window)
    result: List[float] = []
    running = 0.0

    for i, x in enumerate(data):
        if len(q) == window:
            running -= q[0]
        q.append(x)
        running += x
        if i >= window - 1:
            result.append(running / window)

    return result


def centered_moving_average_deque(data: Sequence[float], window: int) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст: расчёт CMA невозможен")
    _check_window(window, len(data))
    if window % 2 == 0:
        raise ValueError("Окно для центрированного MA должно быть нечётного размера")

    half = window // 2
    result = []
    for i in range(half, len(data) - half):
        q = deque(data[i - half:i + half + 1], maxlen=window)
        result.append(sum(q) / window)
    return result


def exponential_moving_average_deque(data: Sequence[float], alpha: float) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст: расчёт EMA невозможен")
    if not (0 < alpha <= 1):
        raise ValueError(f"alpha должно быть в (0, 1] (получено: {alpha})")

    q = deque(maxlen=1)
    q.append(float(data[0]))
    result = [q[0]]
    for x in data[1:]:
        val = alpha * x + (1 - alpha) * q[0]
        q.append(val)
        result.append(val)
    return result