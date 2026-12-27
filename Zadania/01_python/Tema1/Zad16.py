numbers = [1, 1]
while len(numbers) < 17:
    numbers.append(numbers[-1] + numbers[-2])
first15 = numbers[:15]
print(first15)
print("Сумма:", sum(first15), " F17 - 1 =", numbers[16] - 1)
