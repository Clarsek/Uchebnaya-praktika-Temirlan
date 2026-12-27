found = []
for a in range(1, 10):
    for b in range(10):
        for c in range(10):
            number = 100 * a + 10 * b + c
            if a ** 3 + b ** 3 + c ** 3 == number:
                found.append(number)
print(found, "сумма:", sum(found))
