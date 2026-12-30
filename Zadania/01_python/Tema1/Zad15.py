pairs = [(1071, 462), (48, 18), (17, 5), (100, 75)]

for ANod, bNod in pairs:
    a = ANod
    b = bNod
    steps = 0

    while b != 0:
        remainder = a % b
        a = b
        b = remainder
        steps += 1

    print(f"Пара ({ANod}, {bNod}): Наибльший общий делитель = {a}, число делений = {steps}")
