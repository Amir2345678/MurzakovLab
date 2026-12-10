"""Чтение числовых рядов из текстовых файлов (txt, csv)."""
from __future__ import annotations

from os import PathLike
from pathlib import Path
from typing import List


def load_series_txt(path: PathLike) -> List[float]:
    """Читает числа из txt (по одному на строку) или csv (через запятую/точку с запятой)."""
    file_path = Path(path)
    if not file_path.exists():
        raise ValueError(f"Файл не найден: {file_path}")

    result = []
    try:
        with file_path.open("r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                parts = line.replace(";", " ").replace(",", " ").split()
                for part in parts:
                    try:
                        result.append(float(part))
                    except ValueError as err:
                        raise ValueError(
                            f"В файле {file_path} на строке {line_num} "
                            f"найдено не число: {part!r}"
                        ) from err
    except OSError as err:
        raise ValueError(f"Не удалось прочитать файл {file_path}: {err}") from err

    if not result:
        raise ValueError(f"Файл {file_path} пуст или не содержит чисел")
    return result