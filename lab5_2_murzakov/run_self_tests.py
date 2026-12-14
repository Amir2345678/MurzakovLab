"""Автономный запуск проверок без pytest."""
from __future__ import annotations

import tempfile
from pathlib import Path

from num_series import (
    simple_moving_average,
    centered_moving_average,
    exponential_moving_average,
    simple_moving_average_deque,
    mean, median, spread, summarize,
    save_series_json, load_series_json,
    load_series_txt, load_series_csv,
)

CHECKS = []


def check(func):
    CHECKS.append(func)
    return func


@check
def test_sma_control_point():
    assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]


@check
def test_sma_matches_deque():
    data = [1.0, 2.5, -3.0, 4.5, 5.0, 6.25]
    for w in (1, 2, 3, 6):
        assert simple_moving_average(data, w) == simple_moving_average_deque(data, w)


@check
def test_ema_alpha_one():
    data = [1.0, 5.0, -2.0, 3.0]
    assert exponential_moving_average(data, 1.0) == data


@check
def test_stats_basic():
    assert mean([1, 2, 3, 4]) == 2.5
    assert median([3, 1, 2]) == 2
    assert spread([1, 2, 3]) == 2


@check
def test_json_roundtrip():
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "series.json"
        save_series_json([1.0, 2.0, 3.0], p, meta={"kind": "test"})
        loaded, meta = load_series_json(p, with_meta=True)
        assert loaded == [1.0, 2.0, 3.0]
        assert meta["kind"] == "test"


@check
def test_txt_csv_load():
    with tempfile.TemporaryDirectory() as td:
        p1 = Path(td) / "a.txt"
        p1.write_text("# comment\n1.0\n2.0\n", encoding="utf-8")
        assert load_series_txt(p1) == [1.0, 2.0]

        p2 = Path(td) / "a.csv"
        p2.write_text("value\n1.0;2.0\n", encoding="utf-8")
        assert load_series_csv(p2) == [1.0, 2.0]


def main() -> int:
    failed = 0
    for func in CHECKS:
        try:
            func()
            print(f"OK   {func.__name__}")
        except AssertionError as err:
            failed += 1
            print(f"FAIL {func.__name__}: {err}")
    if failed:
        print(f"Провалено проверок: {failed}")
        return 1
    print("Все проверки пройдены.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())