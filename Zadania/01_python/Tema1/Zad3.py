for amount in (8500, 10000, 25000, 50000):
    if amount >= 50000:
        discount = 10
    elif amount >= 10000:
        discount = 5
    else:
        discount = 0
    total = amount * (100 - discount) / 100
    print(f"{amount} тенге -> скидка {discount} %, к оплате {total:.0f} тенге")
