import math


def input_float(prompt, min_val, max_val):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Ошибка: введите число.")
            continue

        if min_val <= value <= max_val:
            return value
        print(f"Ошибка: значение должно быть в диапазоне {min_val}..{max_val}.")


def choose_mode():
    print("\nВыберите материал вала:")
    print("1 — сталь 45 ([τ] = 25 МПа)")
    print("2 — сталь 40Х ([τ] = 35 МПа)")
    print("3 — титан ([τ] = 45 МПа)")
    print("0 — выход")

    while True:
        choice = input("Режим: ").strip()
        match choice:
            case "1":
                return 1, "сталь 45", 25.0
            case "2":
                return 2, "сталь 40Х", 35.0
            case "3":
                return 3, "титан", 45.0
            case "0":
                return 0, None, None
            case _:
                print("Ошибка: выберите 0, 1, 2 или 3.")


def calc_shaft(T, d, L):
    tau = 16.0 * T * 1000.0 / (math.pi * d ** 3)
    G = 8e4
    phi_rad = (T * 1000.0 * L * 32.0) / (G * math.pi * d ** 4)
    phi_deg = math.degrees(phi_rad)
    return tau, phi_rad, phi_deg


def classify_load(ratio):
    if ratio < 0.5:
        return "большой запас"
    elif ratio <= 1.0:
        return "допустимо"
    else:
        return "недопустимо"


def main():
    while True:
        mode, material, tau_allow = choose_mode()
        if mode == 0:
            print("Выход.")
            break

        T = input_float("Крутящий момент T, Н·м (0.1..10000): ", 0.1, 10000.0)
        d = input_float("Диаметр вала d, мм (5..300): ", 5.0, 300.0)
        L = input_float("Длина вала L, мм (10..3000): ", 10.0, 3000.0)

        tau, phi_rad, phi_deg = calc_shaft(T, d, L)
        ratio = tau / tau_allow
        load_class = classify_load(ratio)

        print("\n--- Результат ---")
        print(f"Материал: {material}")
        print(f"Допускаемое напряжение [τ]: {tau_allow:.1f} МПа")
        print(f"Напряжение кручения τ: {tau:.2f} МПа")
        print(f"Коэффициент использования τ/[τ]: {ratio:.3f}")
        print(f"Угол закручивания: {phi_rad:.6f} рад ({phi_deg:.4f}°)")
        print(f"Класс нагружения: {load_class}")
        if tau <= tau_allow:
            print("Проверка прочности: τ ≤ [τ] — выполняется")
        else:
            print("Проверка прочности: τ ≤ [τ] — НЕ выполняется")


if __name__ == "__main__":
    main()