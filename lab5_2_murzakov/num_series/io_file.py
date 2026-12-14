"""Чтение числовых рядов из TXT, CSV и автовыбор формата."""
from __future__ import annotations

from os import PathLike
from pathlib import Path
from typing import List


def load_series_txt(path: PathLike) -> List[float]:
    file_path = Path(path)
    if not file_path.exists():
        raise ValueError(f"Файл не найден: {file_path}")

    result = []
    try:
        with file_path.open("r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.replace(";", " ").replace(",", " ").split()
                for part in parts:
                    try:
                        result.append(float(part))
                    except ValueError as err:
                        raise ValueError(
                            f"{file_path}:{line_num}: найдено не число: {part!r}"
                        ) from err
    except OSError as err:
        raise ValueError(f"Не удалось прочитать файл {file_path}: {err}") from err

    if not result:
        raise ValueError(f"Файл {file_path} не содержит чисел")
    return result


def load_series_csv(path: PathLike) -> List[float]:
    file_path = Path(path)
    if not file_path.exists():
        raise ValueError(f"Файл не найден: {file_path}")

    result = []
    try:
        with file_path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.replace(";", " ").replace(",", " ").split()
                for part in parts:
                    try:
                        result.append(float(part))
                    except ValueError:
                        continue
    except OSError as err:
        raise ValueError(f"Не удалось прочитать файл {file_path}: {err}") from err

    if not result:
        raise ValueError(f"Файл {file_path} не содержит чисел")
    return result


def load_series_auto(path: PathLike) -> List[float]:
    path_str = str(path).lower()
    if path_str.endswith(".json"):
        from .io_json import load_series_json
        return load_series_json(path)
    if path_str.endswith(".csv"):
        return load_series_csv(path)
    return load_series_txt(path)