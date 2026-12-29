years = [1900, 2000, 2024, 2026, 2100]

for year in years:
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year} — високосный год")
    else:
        print(f"{year} — невисокосный год")