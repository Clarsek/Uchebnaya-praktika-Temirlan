from orders import orders

print("--- 8 ---")
by_cat = {}
for number, client, category, amount in orders:
    by_cat.setdefault(category, []).append(amount)
for category, values in by_cat.items():
    print(category, round(sum(values) / len(values), 1))

print("--- 9 ---")
unique = list(dict.fromkeys(o[1] for o in orders))
print("С сохранением порядка:", unique)
print("Множество:", set(o[1] for o in orders))

print("--- 10 ---")
for title, order in (("Крупнейший", max(orders, key=lambda o: o[3])),
                     ("Мельчайший", min(orders, key=lambda o: o[3]))):
    number, client, category, amount = order
    print(title, number, client, category, amount)

print("--- 11 ---")
numbers = [o[0] for o in orders]
print(numbers[:3], numbers[-3:], numbers[::2], numbers[::-1], sep="\n")

print("--- 12 ---")


def who(category):
    return {o[1] for o in orders if o[2] == category}


print("а:", sorted(who("Ноутбуки") - who("Мониторы")))
print("б:", sorted(who("Клавиатуры") & who("Мыши")))
print("в:", sorted(who("Мониторы") - who("Клавиатуры")))
print("г:", sorted(c for c in {o[1] for o in orders}
                   if len({o[2] for o in orders if o[1] == c}) >= 3))

print("--- 13 ---")
counts = {category: len(values) for category, values in by_cat.items()}
print(counts)
print("Лидер:", min(counts, key=lambda c: (-counts[c], c)))

print("--- 14 ---")
print([o[0] for o in sorted(orders, key=lambda o: (o[1], -o[3]))])

print("--- 15 ---")
discounted = [(n, c, cat, s * 90 // 100 if c == "Асель" else s)
              for n, c, cat, s in orders]
print([(o[0], o[3]) for o in discounted if o[1] == "Асель"])
print("До:", sum(o[3] for o in orders if o[1] == "Асель"),
      "после:", sum(o[3] for o in discounted if o[1] == "Асель"))
print("Сумма исходного списка:", sum(o[3] for o in orders))

print("--- 16 ---")
total = sum(o[3] for o in orders)
shares = {c: round(sum(v) * 100 / total, 1) for c, v in by_cat.items()}
print(shares, "сумма:", round(sum(shares.values()), 1))
