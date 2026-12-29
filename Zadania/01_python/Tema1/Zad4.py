# Цикл for: найти сумму и количество чисел от 1 до 100, кратных 3
sum = 0
n = 0

for i in range(1,101):
    if i % 3 == 0:
        n = n+1
        sum += i
        
print(f"Sum: {sum}" )
print(f"Kolvo: {n}")
