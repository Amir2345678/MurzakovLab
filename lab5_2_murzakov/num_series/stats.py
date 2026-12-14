"""Базовые статистические показатели."""
from __future__ import annotations

from typing import Dict, Sequence


def _ensure_not_empty(data: Sequence[float]) -> None:
    if not data:
        raise ValueError("Ряд пуст: расчёт статистики невозможен")


def mean(data: Sequence[float]) -> float:
    """Среднее арифметическое."""
    _ensure_not_empty(data)
    return sum(data) / len(data)


def median(data: Sequence[float]) -> float:
    """Медиана."""
    _ensure_not_empty(data)
    s = sorted(data)
    k = len(s) // 2
    if len(s) % 2:
        return float(s[k])
    return (s[k - 1] + s[k]) / 2.0


def spread(data: Sequence[float]) -> float:
    """Размах: max - min."""
    _ensure_not_empty(data)
    return float(max(data) - min(data))


def summarize(data: Sequence[float]) -> Dict[str, float]:
    """Сводный отчёт."""
    _ensure_not_empty(data)
    return {
        "count": len(data),
        "mean": mean(data),
        "median": median(data),
        "spread": spread(data),
        "min": float(min(data)),
        "max": float(max(data)),
    }


def autocorrelation_lag1(data: Sequence[float]) -> float:
    """Автокорреляция первого порядка (лаг-1)."""
    _ensure_not_empty(data)
    n = len(data)
    if n < 2:
        raise ValueError("Для расчета автокорреляции нужно минимум 2 элемента")

    m = mean(data)
    num = sum((data[i] - m) * (data[i - 1] - m) for i in range(1, n))
    den = sum((x - m) ** 2 for x in data)
    if den == 0:
        return 0.0
    return num / den