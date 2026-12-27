for first, second in ((1071, 462), (48, 18), (17, 5), (100, 75)):
    a, b = first, second
    divisions = 0
    while b != 0:
        a, b = b, a % b
        divisions += 1
    print((first, second), "НОД:", a, "делений:", divisions)
