n = int(input("Введите натуральное число: "))
if n <= 0:
    print("Error")
else:
    sum = 0
    count = 0
    while n > 0:
        sum += n % 10   
        count = count + 1
        n //= 10              
    print(f"Сумма цифр: {sum}")
    print(f"Количество цифр: {count}")



