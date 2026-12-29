
length = float(input("Введите длину помещения: "))
width = float(input("Введите ширину помещения: "))
price = float(input("Введите цену покрытия за 1 м2: "))

area = length * width
cost = area * price

print(f"Площадь помещения: {area} м2")
print(f"Стоимость покрытия: {cost}")