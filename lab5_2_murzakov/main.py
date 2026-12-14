"""CLI: демонстрация модульного приложения обработки числовых рядов."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import List

from num_series import (
    random_series, sine_series, trend_series, ar1_series,
    summarize, autocorrelation_lag1,
    simple_moving_average, centered_moving_average, exponential_moving_average,
    benchmark_moving_average,
    save_series_json, load_series_json,
    load_series_auto,
)


def build_series(kind: str, n: int, seed: int) -> List[float]:
    if kind == "random":
        return random_series(n, low=-50, high=50, seed=seed)
    if kind == "sine":
        return sine_series(n, amplitude=10, frequency=2, noise=1.5, seed=seed)
    if kind == "trend":
        return trend_series(n, start=0, step=1.0, noise=0.5, seed=seed)
    if kind == "ar1":
        return ar1_series(n, phi=0.7, noise_std=1.0, seed=seed)
    raise ValueError(f"Неизвестный тип ряда: {kind!r}")


def save_csv(data: List[float], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["i", "value"])
        for i, v in enumerate(data):
            w.writerow([i, v])


def print_series(title: str, values: List[float], fmt: str = "{:>10.3f}") -> None:
    print(f"\n{title} (n={len(values)}):")
    show = values[:15]
    print(" " + " ".join(fmt.format(v) for v in show) + (" ..." if len(values) > 15 else ""))


def print_stats(stats: dict, acf: float | None = None) -> None:
    print(f"Среднее арифметическое : {stats['mean']:>10.4f}")
    print(f"Медиана                : {stats['median']:>10.4f}")
    print(f"Размах (max - min)     : {stats['spread']:>10.4f}")
    print(f"min / max              : {stats['min']:>10.4f} / {stats['max']:>10.4f}")
    if acf is not None:
        print(f"Автокорреляция (lag-1) : {acf:>10.4f}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Алгоритмическая обработка числовых рядов",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--kind", choices=["random", "sine", "trend", "ar1"], default="ar1",
                        help="тип генерируемого ряда")
    parser.add_argument("--n", type=int, default=800, help="количество точек")
    parser.add_argument("--window", type=int, default=10, help="размер окна MA")
    parser.add_argument("--alpha", type=float, default=0.3, help="коэффициент EMA")
    parser.add_argument("--seed", type=int, default=42, help="зерно ГПСЧ")
    parser.add_argument("--json", action="store_true", help="вывод в JSON")
    parser.add_argument("--export", metavar="FILE", help="экспорт в CSV")
    parser.add_argument("--save", metavar="FILE", help="сохранить ряд (json/csv/txt)")
    parser.add_argument("--load", metavar="FILE", help="загрузить ряд (json/csv/txt)")
    parser.add_argument("--save-json", metavar="FILE", help="алиас для JSON")
    parser.add_argument("--load-json", metavar="FILE", help="алиас для JSON")
    parser.add_argument("--benchmark", action="store_true", help="замер list vs deque")
    return parser


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.load or args.load_json:
            path = args.load_json or args.load
            data = load_series_json(path) if args.load_json else load_series_auto(path)
        else:
            data = build_series(args.kind, args.n, args.seed)

        stats = summarize(data)
        sma = simple_moving_average(data, args.window)
        ema = exponential_moving_average(data, args.alpha)
        acf = autocorrelation_lag1(data) if args.kind == "ar1" or args.load or args.load_json else None
    except ValueError as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1

    if args.save_json:
        save_series_json(data, args.save_json, meta={"kind": args.kind})
        print(f"Ряд сохранён в {args.save_json}")
    elif args.save:
        if str(args.save).lower().endswith(".json"):
            save_series_json(data, args.save, meta={"kind": args.kind})
        else:
            save_csv(data, args.save)
        print(f"Ряд сохранён в {args.save}")

    if args.export:
        save_csv(data, args.export)
        print(f"Экспортировано в {args.export}")

    if args.json:
        print(json.dumps({
            "data": data, "stats": stats, "sma": sma, "ema": ema,
            "acf": acf, "benchmark": benchmark_moving_average(data, args.window, repeats=5) if args.benchmark else None
        }, indent=2, ensure_ascii=False))
        return 0

    print("=" * 60)
    print(f"Тип ряда: {args.kind if not (args.load or args.load_json) else 'загружен из файла'}, n = {len(data)}")
    print("-" * 60)
    print_stats(stats, acf)
    print_series("Исходный ряд (первые 15)", data)
    print_series(f"SMA (window={args.window})", sma)
    print_series(f"EMA (alpha={args.alpha})", ema)

    if args.benchmark:
        bench = benchmark_moving_average(data, args.window, repeats=10)
        print("\nБЕНЧМАРК (list vs deque):")
        print(f"list  : {bench['list']:.6f} сек")
        print(f"deque : {bench['deque']:.6f} сек")

    if args.kind == "ar1" and not (args.load or args.load_json):
        print("\nКРАЕВОЙ КЕЙС (Вариант 15):")
        print(f"Размах исходного: {max(data) - min(data):.4f}")
        print(f"Размах SMA: {max(sma) - min(sma):.4f}")
        print(f"Размах EMA: {max(ema) - min(ema):.4f}")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())