import math
sqr = [(1, -5, 6),(1, 2, 1),(1, 1, 1),(2, -3, -2)]
for a, b, c in sqr:
    print(f"Уравнение: {a}x^2 + ({b})x + ({c}) = 0")

    if a == 0: 
        print("  Это не квадратное уравнение (a = 0).")
        continue
    d = b ** 2 - 4 * a * c
    if d > 0:
        x1 = (-b - math.sqrt(d)) / (2 * a)
        x2 = (-b + math.sqrt(d)) / (2 * a)
        print(f"  Дискриминант D = {d} > 0, два корня: x1 = {x1}, x2 = {x2}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"  Дискриминант D = 0, один корень: x = {x}")
    else:
        print(f"  Дискриминант D = {d} < 0, нет вещественных корней")