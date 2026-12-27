number = 48275
digit_sum = 0
digit_count = 0
while number > 0:
    digit_sum += number % 10   # последняя цифра
    digit_count += 1
    number //= 10              # отбросить последнюю цифру
print("Сумма цифр:", digit_sum)
print("Количество цифр:", digit_count)
