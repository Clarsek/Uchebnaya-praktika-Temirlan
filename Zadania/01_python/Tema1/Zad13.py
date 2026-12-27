for a, b, c in ((1, -5, 6), (1, 2, 1), (1, 1, 1), (2, -3, -2)):
    d = b * b - 4 * a * c
    if d > 0:
        x1 = (-b - d ** 0.5) / (2 * a)
        x2 = (-b + d ** 0.5) / (2 * a)
        print((a, b, c), f"D = {d}: x1 = {x1:.1f}; x2 = {x2:.1f}")
    elif d == 0:
        print((a, b, c), f"D = 0: x = {-b / (2 * a):.1f}")
    else:
        print((a, b, c), f"D = {d}: вещественных корней нет")
