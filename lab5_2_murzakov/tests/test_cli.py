"""Интеграционные тесты CLI через subprocess."""
import os
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def run_cli(*args):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "main.py"), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        cwd=PROJECT_ROOT,
    )


def test_cli_basic():
    res = run_cli("--kind", "sine", "--n", "10", "--window", "3", "--seed", "1")
    assert res.returncode == 0
    assert res.stdout is not None
    assert "Среднее арифметическое" in res.stdout


def test_cli_error_window_too_big():
    res = run_cli("--n", "5", "--window", "10")
    assert res.returncode == 1
    assert res.stderr is not None
    assert "Ошибка" in res.stderr


def test_cli_benchmark():
    res = run_cli("--kind", "random", "--n", "50", "--window", "5", "--benchmark")
    assert res.returncode == 0
    assert res.stdout is not None
    assert "list" in res.stdout
    assert "deque" in res.stdout


def test_cli_save_load_json(tmp_path):
    file_path = tmp_path / "series.json"
    res_save = run_cli("--kind", "sine", "--n", "10", "--window", "3", "--save", str(file_path))
    assert res_save.returncode == 0
    assert file_path.exists()

    res_load = run_cli("--load", str(file_path), "--window", "3")
    assert res_load.returncode == 0
    assert res_load.stdout is not None
    assert "загружен" in res_load.stdout