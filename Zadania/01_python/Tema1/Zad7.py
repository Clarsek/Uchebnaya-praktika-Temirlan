start = 500000
deposit = start
years = 0
while deposit < 2 * start:
    deposit *= 1.08            # начисление 8 % за год
    years += 1
    print(f"Год {years}: {deposit:.2f} тенге")
print("Срок:", years, "лет")
