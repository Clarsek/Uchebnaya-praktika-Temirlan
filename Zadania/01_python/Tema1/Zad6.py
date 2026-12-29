# Вложенные циклы и условия: вывести все простые числа до 50
kolvo = 0
for num in range(2, 51):
    nat = True

    for i in range(2, num):
        if num % i == 0:
            nat = False
            break

    if nat:
        print(num)
        kolvo = kolvo + 1
        
print(f" Количество простых чисел: {kolvo}")
