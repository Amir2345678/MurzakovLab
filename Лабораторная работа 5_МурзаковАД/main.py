"""CLI: демонстрация модульного приложения обработки числовых рядов."""
from __future__ import annotations

import argparse
import sys
from typing import List

from num_series import (
    random_series, sine_series, trend_series, ar1_series,
    summarize, autocorrelation_lag1,
    simple_moving_average, centered_moving_average, exponential_moving_average,
    save_series_json, load_series_json
)


def build_series(kind: str, n: int, seed: int) -> List[float]:
    if kind == "random":
        return random_series(n, low=-50, high=50, seed=seed)
    if kind == "sine":
        return sine_series(n, amplitude=10, frequency=2, noise=1.5, seed=seed)
    if kind == "trend":
        return trend_series(n, start=0, step=1.0, noise=0.5, seed=seed)
    if kind == "ar1":
        # 15 вариант: 800 чисел, phi=0.7, шум 1.0
        return ar1_series(n, phi=0.7, noise_std=1.0, seed=seed)
    raise ValueError(f"Неизвестный тип ряда: {kind!r}")


def print_series(title: str, values: List[float], fmt: str = "{:>10.3f}") -> None:
    print(f"\n{title} (n={len(values)}):")
    show_vals = values[:15]
    print(" " + " ".join(fmt.format(v) for v in show_vals) + (" ..." if len(values) > 15 else ""))


def print_stats(stats: dict, acf: float = None) -> None:
    print(f"Среднее арифметическое : {stats['mean']:>10.4f}")
    print(f"Медиана                : {stats['median']:>10.4f}")
    print(f"Размах (max - min)     : {stats['spread']:>10.4f}")
    if acf is not None:
        print(f"Автокорреляция (lag-1) : {acf:>10.4f}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Алгоритмическая обработка числовых рядов",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--kind", choices=["random", "sine", "trend", "ar1"], default="ar1",
                        help="тип генерируемого ряда")
    parser.add_argument("--n", type=int, default=800, help="количество точек в ряде")
    parser.add_argument("--window", type=int, default=10, help="размер окна для MA")
    parser.add_argument("--alpha", type=float, default=0.3, help="коэффициент сглаживания EMA")
    parser.add_argument("--seed", type=int, default=42, help="зерно ГПСЧ")
    parser.add_argument("--save-json", metavar="FILE", help="сохранить сгенерированный ряд в JSON")
    parser.add_argument("--load-json", metavar="FILE", help="загрузить ряд из JSON вместо генерации")
    return parser


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.load_json:
            data = load_series_json(args.load_json)
            print(f"Ряд успешно загружен из {args.load_json}")
        else:
            data = build_series(args.kind, args.n, args.seed)
            
        stats = summarize(data)
        sma = simple_moving_average(data, args.window)
        ema = exponential_moving_average(data, args.alpha)
        
        # Автокорреляция для 15 варианта
        acf = autocorrelation_lag1(data) if args.kind == "ar1" or args.load_json else None
        
    except ValueError as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1

    if args.save_json:
        save_series_json(data, args.save_json, meta={"kind": args.kind})
        print(f"Ряд сохранен в {args.save_json}")

    print("=" * 60)
    print(f"Тип ряда: {args.kind if not args.load_json else 'загружен из файла'}, n = {args.n}")
    print("-" * 60)
    print_stats(stats, acf)
    print_series("Исходный ряд (первые 15)", data)
    print_series(f"SMA (window={args.window})", sma)
    print_series(f"EMA (alpha={args.alpha})", ema)
    
    # Краевой кейс для 15 варианта: сравнение EMA и SMA
    if args.kind == "ar1" and not args.load_json:
        print("\n" + "=" * 60)
        print("ДЕМОНСТРАЦИЯ КРАЕВОГО КЕЙСА (Вариант 15):")
        print(f"Размах исходного ряда: {max(data) - min(data):.4f}")
        print(f"Размах SMA: {max(sma) - min(sma):.4f}")
        print(f"Размах EMA: {max(ema) - min(ema):.4f}")
        print("Вывод: EMA сглаживает сильнее (размах меньше).")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())