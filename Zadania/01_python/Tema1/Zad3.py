amount = float(input("Введите сумму покупки: "))

if amount < 0:
    print("Error!!!!!")
else:
    if amount >= 10000:
        discount_percent = 10
    elif amount >= 5000:
        discount_percent = 5
    elif amount >= 1000:
        discount_percent = 1
    else:
        discount_percent = 0

    
    discount_sum = amount * discount_percent / 100
    total = amount - discount_sum

    print(f"Скидка: {discount_percent} % ({discount_sum})")
    print(f"К оплате: {total}")