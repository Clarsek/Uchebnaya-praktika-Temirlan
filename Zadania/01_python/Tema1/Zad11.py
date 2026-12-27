sets = [(3, 4, 5), (5, 5, 5), (5, 5, 8), (6, 7, 8), (1, 2, 3), (2, 3, 6)]
for a, b, c in sets:
    if not (a < b + c and b < a + c and c < a + b):
        print((a, b, c), "не существует")
        continue
    if a == b == c:
        kind = "равносторонний"
    elif a == b or b == c or a == c:
        kind = "равнобедренный"
    else:
        kind = "разносторонний"
    x, y, z = sorted((a, b, c))
    if x * x + y * y == z * z:
        kind += ", прямоугольный"
    print((a, b, c), kind)
