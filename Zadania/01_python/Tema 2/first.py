from orders import orders

print("--- Задание 1 ---")
sums = [order[3] for order in orders]
print("Сумма:", sum(sums), "Мин:", min(sums), "Макс:", max(sums))
print("Среднее:", sum(sums) / len(sums))

print("--- Задание 2 ---")
for order in sorted(orders, key=lambda o: o[3], reverse=True)[:3]:
    print(order)

print("--- Задание 3 ---")
print([number for number, client, category, amount in orders if amount > 100000])

print("--- Задание 4 ---")
clients = {o[1] for o in orders}
categories = {o[2] for o in orders}
print("Клиенты:", sorted(clients))
print("Категории:", sorted(categories))
monitors = {o[1] for o in orders if o[2] == "Мониторы"}
mice = {o[1] for o in orders if o[2] == "Мыши"}
print("Мониторы и Мыши:", sorted(monitors & mice))

print("--- Задание 5 ---")
by_category = {}
by_client = {}
for number, client, category, amount in orders:
    by_category[category] = by_category.get(category, 0) + amount
    total, count = by_client.get(client, (0, 0))
    by_client[client] = (total + amount, count + 1)
print(by_category)
print(by_client)

print("--- Задание 6 ---")
best = max(by_client, key=lambda name: by_client[name][0])
print("Лучший клиент:", best, by_client[best][0])
ordered = sorted(sums)
middle = len(ordered) // 2
if len(ordered) % 2 == 0:
    median = (ordered[middle - 1] + ordered[middle]) / 2
else:
    median = ordered[middle]
print("Медиана:", median)
