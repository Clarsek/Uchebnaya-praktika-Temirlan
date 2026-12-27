total = 0
count = 0
for number in range(1, 101):
    if number % 3 == 0:        # число кратно 3
        total += number
        count += 1
print("Сумма:", total)
print("Количество:", count)
