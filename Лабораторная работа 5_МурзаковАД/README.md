# num_series_app — Лабораторная работа №5

## Запуск
python main.py --kind sine --n 20 --window 3 --alpha 0.3 --seed 7

## Тесты
pytest -v
# или
python run_self_tests.py

## Пример
python main.py --kind trend --n 30 --window 5 --export out.csv
python main.py --kind random --n 10 --json