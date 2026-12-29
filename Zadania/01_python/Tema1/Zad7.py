# Цикл while с накоплением: определить срок, за который вклад вырастет не менее чем вдвое
deposit = float(input("Введите сумму: "))
rate = float(input("Введите годовой процент: "))

target = deposit * 2
current = deposit
years = 0

while current < target:
    current += current * rate / 100
    years += 1
    print(f"{years}-й Год : {current}")

print(f"Вклад вырастет не менее чем вдвое через {years} лет.")
print(f"Итоговая сумма: {current}") 