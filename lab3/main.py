# Лабораторная работа 3, вариант 15

# 1. Лыжник (for)
dist = 10.0
total_7 = 10.0
print("Задание 1:")
for day in range(2, 11):
    dist *= 1.1
    print(f"День {day}: {dist:.2f} км")
    if day <= 7:
        total_7 += dist
print(f"Сумма за 7 дней: {total_7:.2f} км")

# 2. Сумма и произведение цифр (while)
n = abs(int(input("\nВведите целое число: ")))
if n == 0:
    print("Сумма: 0, Произведение: 0")
else:
    s = 0
    p = 1
    while n > 0:
        d = n % 10
        s += d
        p *= d
        n //= 10
    print("Сумма цифр:", s)
    print("Произведение цифр:", p)

# 3. Количество букв «т» в строке
text = input("\nВведите строку: ")
count_t = 0
for ch in text:
    if ch.lower() == "т":
        count_t += 1
print("Количество букв «т»:", count_t)
