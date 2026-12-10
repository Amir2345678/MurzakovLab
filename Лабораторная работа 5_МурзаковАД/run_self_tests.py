from num_series import (
    simple_moving_average, median, mean, spread,
    exponential_moving_average,
)

def check(name, cond):
    print(("OK  " if cond else "FAIL") + f"  {name}")
    assert cond, name

check("SMA control point",
      simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0])
check("mean", mean([1, 2, 3, 4]) == 2.5)
check("median odd", median([3, 1, 2]) == 2)
check("spread", spread([1, 2, 3]) == 2)
check("EMA", exponential_moving_average([1, 2, 3], 0.5) == [1.0, 1.5, 2.25])
print("Все проверки пройдены.")