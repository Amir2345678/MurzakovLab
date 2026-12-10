from __future__ import annotations
import math
import random
from typing import List, Optional
def _validate_n(n: int) -> None:
    try:
        is_positive_int = (n > 0) and (int(n) == n)
    except (TypeError, ValueError) as err:
        raise ValueError(
            f"n должно быть положительным целым числом "
            f"(получено: {n!r}; причина: {err.args[0]})"
        ) from err
    if not is_positive_int:
        raise ValueError(
            f"n должно быть положительным целым числом (получено: {n!r})"
        )
def random_series(n: int,
                  low: float = -100.0,
                  high: float = 100.0,
                  seed: Optional[int] = None) -> List[float]:
    _validate_n(n)
    if low >= high:
        raise ValueError(f"low должно быть меньше high (получено: {low} >= {high})")
    rng = random.Random(seed)
    return [rng.uniform(low, high) for _ in range(n)]
def sine_series(n: int,
                amplitude: float = 1.0,
                frequency: float = 1.0,
                noise: float = 0.0,
                seed: Optional[int] = None) -> List[float]:
    _validate_n(n)
    rng = random.Random(seed)
    return [
        amplitude * math.sin(2 * math.pi * frequency * i / n)
        + (rng.uniform(-noise, noise) if noise else 0.0)
        for i in range(n)
    ]
def trend_series(n: int,
                 start: float = 0.0,
                 step: float = 1.0,
                 noise: float = 0.0,
                 seed: Optional[int] = None) -> List[float]:
    _validate_n(n)
    rng = random.Random(seed)
    return [
        start + step * i + (rng.uniform(-noise, noise) if noise else 0.0)
        for i in range(n)
    ]
def ar1_series(n: int,
               phi: float = 0.7,
               noise_std: float = 1.0,
               seed: Optional[int] = None) -> List[float]:
    """Генерация AR(1)-процесса: x[0] = 0; x[i] = phi * x[i-1] + шум."""
    _validate_n(n)
    rng = random.Random(seed)
    result = [0.0]
    for _ in range(1, n):
        noise = rng.gauss(0, noise_std)
        result.append(phi * result[-1] + noise)
    return result