orders = [
    (101, "Асель", "Ноутбуки", 420000),
    (102, "Данияр", "Мыши", 9500),
    (103, "Асель", "Мыши", 9500),
    (104, "Ермек", "Мониторы", 135000),
    (105, "Данияр", "Клавиатуры", 18000),
    (106, "Мадина", "Ноутбуки", 385000),
    (107, "Ермек", "Клавиатуры", 18000),
    (108, "Асель", "Мониторы", 135000),
    (109, "Мадина", "Мыши", 7500),
    (110, "Данияр", "Мониторы", 98000)
]

# Задание 1 
# amounts = []
# total_amount = 0
# for order in orders:
#     amounts.append(order[3])
#     total_amount = total_amount + order[3]

# min_amount = amounts[0]
# max_amount = amounts[0]
# for a in amounts:
#     if a < min_amount:
#         min_amount = a
#     if a > max_amount:
#         max_amount = a
# avg_amount = total_amount / len(amounts)
# print("Сумма:", total_amount, "Мин:", min_amount, "Макс:", max_amount, "Среднее:", avg_amount)

# # Задание 2
# sorted_orders = sorted(orders, key=lambda x: x[3], reverse=True)
# print("Топ-3 заказа:", sorted_orders[:3])

# Задание 3
# big_orders = [order[0] for order in orders if order[3] > 100000]
# print("Заказы свыше 100 000:", big_orders)

# # Задание 4
# clients = set()
# categories = set()
# monitors_buyers = set()
# mice_buyers = set()
# for order in orders:
#     clients.add(order[1])
#     categories.add(order[2])
#     if order[2] == "Мониторы":
#         monitors_buyers.add(order[1])
#     if order[2] == "Мыши":
#         mice_buyers.add(order[1])
# both_buyers = monitors_buyers.intersection(mice_buyers)
# print("Клиентов:", len(clients), "Категорий:", len(categories))
# print("Купили и Мониторы, и Мыши:", both_buyers)

# Задание 5
# rev_by_cat = {}
# rev_by_client = {}
# cnt_by_client = {}
# for order in orders:
#     client = order[1]
#     cat = order[2]
#     amount = order[3]
#     if cat in rev_by_cat:
#         rev_by_cat[cat] = rev_by_cat[cat] + amount
#     else:
#         rev_by_cat[cat] = amount
#     if client in rev_by_client:
#         rev_by_client[client] = rev_by_client[client] + amount
#         cnt_by_client[client] = cnt_by_client[client] + 1
#     else:
#         rev_by_client[client] = amount
#         cnt_by_client[client] = 1
# print("Выручка по категориям:", rev_by_cat)
# print("Выручка по клиентам:", rev_by_client)
# print("Число заказов по клиентам:", cnt_by_client)

# # Задание 6
# top_client = ""
# top_rev = -1

# for client in rev_by_client:
#     if rev_by_client[client] > top_rev:
#         top_rev = rev_by_client[client]
#         top_client = client
# sorted_amounts = sorted(amounts)
# mid = len(sorted_amounts) // 2
# if len(sorted_amounts) % 2 == 0:
#     median = (sorted_amounts[mid - 1] + sorted_amounts[mid]) / 2
# else:
#     median = sorted_amounts[mid]
# print("Клиент с макс. выручкой:", top_client, top_rev)
# print("Медиана сумм:", median)



# Задание 8
# cat_sums = {}
# for order in orders:
#     cat = order[2]
#     if cat not in cat_sums:
#         cat_sums[cat] = []
#     cat_sums[cat].append(order[3])
# print("Средняя сумма по категориям:")
# for cat in cat_sums:
#     avg = sum(cat_sums[cat]) / len(cat_sums[cat])
#     print(f"  {cat}: {avg}")
# # Задание 9
# unique_clients = []
# for order in orders:
#     if order[1] not in unique_clients:
#         unique_clients.append(order[1])
# print("Порядок появления:", unique_clients)
# print("Множество (порядок не гарантируется):", set(unique_clients))
# # Задание 10
# max_order = max(orders, key=lambda x: x[3])
# min_order = min(orders, key=lambda x: x[3])
# num1, cl1, cat1, s1 = max_order
# num2, cl2, cat2, s2 = min_order
# print(f"Крупнейший:  {num1}, {cl1}, {cat1}, {s1}")
# print(f"  Мельчайший:  {num2}, {cl2}, {cat2}, {s2}")
# Задание 11
# ids = [order[0] for order in orders]
# print("  Первые три:", ids[:3])
# print("  Последние три:", ids[-3:])
# print("  Каждый второй:", ids[::2])
# print("  Обратный порядок:", ids[::-1])
# # Задание 12
# client_cats = {}
# for order in orders:
#     cl = order[1]
#     if cl not in client_cats:
#         client_cats[cl] = set()
#     client_cats[cl].add(order[2])

# notebooks = {c for c in client_cats if "Ноутбуки" in client_cats[c]}
# monitors = {c for c in client_cats if "Мониторы" in client_cats[c]}
# keyboards = {c for c in client_cats if "Клавиатуры" in client_cats[c]}
# mice = {c for c in client_cats if "Мыши" in client_cats[c]}
# print("  (а) Ноутбуки, но не Мониторы:", notebooks - monitors)
# print("  (б) Клавиатуры и Мыши:", keyboards & mice)
# print("  (в) Мониторы, но не Клавиатуры:", monitors - keyboards)
# print("  (г) Не менее 3 категорий:", {c for c in client_cats if len(client_cats[c]) >= 3})



# Задание 13
# cat_counts = {}
# for order in orders:
#     cat = order[2]
#     cat_counts[cat] = cat_counts.get(cat, 0) + 1
# best_cat = sorted(cat_counts.items(), key=lambda x: (-x[1], x[0]))[0][0]
# print(cat_counts, "Лидер:", best_cat)
# # Задание 14
# sorted_two = sorted(orders, key=lambda x: (x[1], -x[3]))
# print("Номера:", [o[0] for o in sorted_two])
# # Задание 15
# new_orders = []
# for num, cl, cat, s in orders:
#     if cl == "Асель":
#         new_orders.append((num, cl, cat, int(s * 0.9)))
#     else:
#         new_orders.append((num, cl, cat, s))
# old_asel = sum(o[3] for o in orders if o[1] == "Асель")
# new_asel = sum(o[3] for o in new_orders if o[1] == "Асель")
# print(f"Асель до: {old_asel}, после: {new_asel}, исходная сумма: {sum(o[3] for o in orders)}")
# # Задание 16
# total_rev = sum(o[3] for o in orders)
# cat_rev = {}
# for o in orders:
#     cat_rev[o[2]] = cat_rev.get(o[2], 0) + o[3]
# pct_sum = 0.0
# for cat, rev in cat_rev.items():
#     pct = round(rev / total_rev * 100, 1)
#     pct_sum = round(pct_sum + pct, 1)
#     print(f"  {cat}: {pct}%")
# print("  Сумма долей:", pct_sum, "%")



