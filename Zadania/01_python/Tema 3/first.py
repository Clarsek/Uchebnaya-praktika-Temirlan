import datetime

# Задание 1
# def normalize_name(text):
#     parts = text.strip().split()
#     normalized = []
#     for part in parts:
#         normalized.append(part.capitalize())
#     return " ".join(normalized)

# print(normalize_name("  иВАНОВ   аЙдар   сЕРИКОВИЧ "))
# # Задание 2 
# # 
# def is_email_valid(email):
#     if " " in email:
#         return False
#     if email.count("@") != 1:
#         return False
#     if ".." in email:
#         return False
#     local, domain = email.split("@")
#     if local == "":
#         return False
#     if "." not in domain:
#         return False
#     if domain.startswith(".") or domain.endswith("."):
#         return False
#     return True
# print(is_email_valid("aidar@mail.kz"), is_email_valid("aidar@@mail.kz"), is_email_valid("aidar@mail..kz"))
# # Задание 3 
# def normalize_phone(phone):
#     digits = ""
#     for ch in phone:
#         if ch.isdigit():
#             digits = digits + ch
#     if len(digits) == 10:
#         return "+7" + digits
#     elif len(digits) == 11 and (digits.startswith("8") or digits.startswith("7")):
#         return "+7" + digits[1:]
#     else:
#         return "ошибка: недостаточно цифр"
# print(normalize_phone("8 (701) 234-56-78"), normalize_phone("87012345"))
# # Задание 4 
# def parse_iin(iin):
#     if len(iin) != 12 or not iin.isdigit():
#         return "ошибка"
#     yy = int(iin[0:2])
#     mm = int(iin[2:4])
#     dd = int(iin[4:6])
#     century_digit = int(iin[6])
#     if century_digit == 1 or century_digit == 2:
#         year = 1800 + yy
#     elif century_digit == 3 or century_digit == 4:
#         year = 1900 + yy
#     elif century_digit == 5 or century_digit == 6:
#         year = 2000 + yy
#     else:
#         return "ошибка"
#     if century_digit % 2 == 1:
#         gender = "мужской"
#     else:
#         gender = "женский"
#     try:
#         birth = datetime.date(year, mm, dd)
#     except ValueError:
#         return "ошибка"
#     return f"{birth.strftime('%Y-%m-%d')}, {gender}"

# print(parse_iin("040315500123"), parse_iin("050230500123"))



# Задание 5 
# log_lines = [
#     "2026-12-01 10:15:32 INFO auth: login user=aidar",
#     "2026-12-01 10:16:05 ERROR auth: invalid password user=aidar",
#     "2026-12-01 10:16:40 WARNING db: slow query 2.4s",
#     "2026-12-01 10:17:12 ERROR db: connection lost host=db01",
#     "2026-12-01 10:18:01 INFO auth: login user=madina",
#     "2026-12-01 10:19:47 ERROR api: timeout endpoint=/orders",
#     "2026-12-01 10:20:30 INFO api: request endpoint=/items",
#     "2026-12-01 10:21:09 WARNING auth: 3 failed attempts user=ermek"
# ]
# levels = {}
# modules = {}
# error_times = []
# users = set()

# for line in log_lines:
#     parts = line.split()
#     time_str = parts[1]
#     level = parts[2]
#     module = parts[3].replace(":", "")
#     if level in levels:
#         levels[level] = levels[level] + 1
#     else:
#         levels[level] = 1
#     if module in modules:
#         modules[module] = modules[module] + 1
#     else:
#         modules[module] = 1
#     if level == "ERROR":
#         error_times.append(time_str)
#     for token in parts:
#         if token.startswith("user="):
#             users.add(token.split("=")[1])

# # Задание 6 
# print(f"\n{'Категория':<12} | {'Значение':<8}")
# print("-" * 24)
# for k, v in levels.items():
#     print(f"{k:<12} | {v:<8}")
# print("-" * 24)
# for k, v in modules.items():
#     print(f"{k:<12} | {v:<8}")
# print("Время ошибок:", ", ".join(error_times))
# print("Пользователи:", ", ".join(sorted(users)))


# Задание 7 
# def is_palindrome(text):
#     clean = ""
#     for ch in text.lower():
#         if ch.isalnum():
#             clean = clean + ch
#     return clean == clean[::-1]

# print("Задание 7:")
# for s in ["Топот", "Шалаш", "Сыр", "Аргентина манит негра", "А роза упала на лапу Азора"]:
#     print(f"  {s}: {'да' if is_palindrome(s) else 'нет'}")

# Задание 8 
# sample_text = "Тестирование это проверка ПО. Тестирование находит ошибки, а ошибки стоят дорого."
# clean_text = sample_text.lower().replace(".", "").replace(",", "")
# words = clean_text.split()
# word_counts = {}
# for w in words:
#     word_counts[w] = word_counts.get(w, 0) + 1
# top2 = sorted(word_counts.items(), key=lambda x: (-x[1], x[0]))[:2]
# print(f" Задание 8: слов={len(words)}, различных={len(word_counts)}, частые={top2}")

# # ЗАДАНИЕ 9 
# ALPHA = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
# def caesar(text, shift):
#     res = ""
#     for ch in text:
#         lower = ch.lower()
#         if lower in ALPHA:
#             idx = (ALPHA.index(lower) + shift) % len(ALPHA)
#             new_ch = ALPHA[idx]
#             res = res + (new_ch.upper() if ch.isupper() else new_ch)
#         else:
#             res = res + ch
#     return res

# print("\nЗадание 9:")
# for w in ["ПРИВЕТ", "Ёлка", "Яблоко"]:
#     enc = caesar(w, 3)
#     dec = caesar(enc, -3)
#     print(f"  {w} -> {enc} -> {dec}")

# # ЗАДАНИЕ 10 
# print("\nЗадание 10:")
# print(" ", f"{1234567.891:,.2f}".replace(",", " ").replace(".", ","))
# print(" ", f"{0.256 * 100:.1f} %".replace(".", ","))
# print(" ", f"{7:03d}")
# print(" ", f"{hex(255)}; {255:b}")
# print(" ", f"«{'Мышь':<10}|{7500:>8}|»")

# # Задание 11 
# rows = [
#     "101;Асель;Ноутбуки;420000",
#     "102;Данияр;Мыши;9500",
#     "105;Данияр;Клавиатуры;18000",
#     "109;Мадина;Мыши;7500"
# ]
# parsed = []
# total_sum = 0
# for row in rows:
#     p = row.split(";")
#     d = {"номер": int(p[0]), "клиент": p[1], "категория": p[2], "сумма": int(p[3])}
#     parsed.append(d)
#     total_sum = total_sum + d["сумма"]
# print(f"\nЗадание 11: {len(parsed)} словаря, сумма={total_sum}, 2-й клиент={parsed[1]['клиент']}")

# # Задание 12
# def is_plate_valid(text):
#     if len(text) != 8:
#         return False
#     if not text[0:3].isdigit():
#         return False
#     for ch in text[3:6]:
#         if not ("A" <= ch <= "Z"):
#             return False
#     if not text[6:8].isdigit():
#         return False
#     region = int(text[6:8])
#     return 1 <= region <= 20
# print("\nЗадание 12:")
# for p in ["123ABC02", "456XYZ14", "12ABC02", "123AB02", "123abc02", "123ABC21", "123ABC00", "123ABC2"]:
#     print(f"  {p}: {'верно' if is_plate_valid(p) else 'неверно'}")
# # Задание 13
# def count_letters(word):
#     vowels = "аеёиоуыэюя"
#     v_cnt = 0
#     c_cnt = 0
#     for ch in word.lower():
#         if ch.isalpha():
#             if ch in vowels:
#                 v_cnt = v_cnt + 1
#             else:
#                 c_cnt = c_cnt + 1
#     return v_cnt + c_cnt, v_cnt, c_cnt
# print("\nЗадание 13:")
# for w in ["программирование", "Информатика", "Тестирование"]:
#     print(f"  {w}: {count_letters(w)}")

# # Задание 14
# def mask_phone(phone):
#     return phone[:5] + "*" * (len(phone) - 9) + phone[-4:]

# def mask_email(email):
#     login, domain = email.split("@")
#     return login[0] + "***" + login[-1] + "@" + domain

# print("\nЗадание 14:")
# print(" ", mask_phone("+77012345678"), mask_email("aidar@mail.kz"))

# # Задание 15
# def short_fio(text):
#     parts = text.strip().split()
#     res = parts[0].capitalize()
#     for p in parts[1:]:
#         res = res + " " + p[0].upper() + "."
#     return res

# print("\nЗадание 15:")
# for f in ["Иванов Айдар Серикович", "Касымова Айгерим", "  сатыбалдиева   мадина  ", "Ермеков Данияр Асхатович"]:
#     print(" ", short_fio(f))


# # Задание 16
# def convert_date(date_str):
#     parts = date_str.split(".")
#     if len(parts) != 3:
#         return "неверная дата"
#     d, m, y = int(parts[0]), int(parts[1]), int(parts[2])
#     try:
#         dt = datetime.date(y, m, d)
#         return dt.strftime("%Y-%m-%d")
#     except ValueError:
#         return "неверная дата"

# print("\nЗадание 16:")
# for ds in ["01.12.2026", "29.02.2026", "29.02.2028", "31.04.2026", "15.13.2026", "31.12.2026"]:
#     print(f"  {ds}: {convert_date(ds)}")

# # Задание 17 
# log_lines = [
#     "2026-12-01 10:15:32 INFO auth: login user=aidar","2026-12-01 10:16:05 ERROR auth: invalid password user=aidar","2026-12-01 10:16:40 WARNING db: slow query 2.4s","2026-12-01 10:17:12 ERROR db: connection lost host=db01",
#     "2026-12-01 10:18:01 INFO auth: login user=madina","2026-12-01 10:19:47 ERROR api: timeout endpoint=/orders","2026-12-01 10:20:30 INFO api: request endpoint=/items","2026-12-01 10:21:09 WARNING auth: 3 failed attempts user=ermek"
# ]
# with_params = 0
# key_counts = {}
# endpoints = []
# for line in log_lines:
#     found = False
#     for token in line.split():
#         if "=" in token:
#             found = True
#             k, v = token.split("=")
#             key_counts[k] = key_counts.get(k, 0) + 1
#             if k == "endpoint":
#                 endpoints.append(v)
#     if found:
#         with_params = with_params + 1
# print(f"\nЗадание 17: записей с параметрами={with_params}, ключи={key_counts}, endpoints={endpoints}")
# # Задание 18
# def rle_encode(text):
#     if text == "":
#         return ""
#     res = ""
#     count = 1
#     for i in range(1, len(text)):
#         if text[i] == text[i - 1]:
#             count = count + 1
#         else:
#             res = res + text[i - 1] + str(count)
#             count = 1
#     res = res + text[-1] + str(count)
#     return res
# def rle_decode(text):
#     res = ""
#     i = 0
#     while i < len(text):
#         ch = text[i]
#         num = int(text[i + 1])
#         res = res + ch * num
#         i = i + 2
#     return res
# print("\nЗадание 18:")
# for s in ["aaabccdddd", "ЯЯЯЯммм", "abc"]:
#     enc = rle_encode(s)
#     print(f"  {s} -> {enc} -> {rle_decode(enc)}")
# print("  x5y2 ->", rle_decode("x5y2"))









# print(normalize_name("  иВАНОВ   аЙдар   сЕРИКОВИЧ "))
# for email in ("aidar@mail.kz", "a.b@kaznu.edu.kz", "aidar@@mail.kz", "aidar@mail",
#               "@mail.kz", "ai dar@mail.kz", "aidar@mail..kz"):
#     print(email, "->", "верно" if is_email_valid(email) else "неверно")
# for phone in ("8 (701) 234-56-78", "+7 777 123 45 67", "7071112233",
#               "+7(705)9998877", "87012345"):
#     try:
#         print(phone, "->", normalize_phone(phone))
#     except ValueError as error:
#         print(phone, "-> ошибка:", error)
# for iin in ("040315500123", "880927400456", "990101300789", "010712600321",
#             "04031550012", "04031550012A", "041315500123", "050230500123"):
#     try:
#         birthday, gender = parse_iin(iin)
#         print(iin, "->", birthday, gender)
#     except ValueError as error:
#         print(iin, "-> ошибка:", error)

# levels, modules, error_times, users = {}, {}, [], set()
# with open("log.txt", encoding="utf-8") as file:
#     for line in file:
#         day, time, level, module, message = line.strip().split(" ", 4)
#         module = module.rstrip(":")
#         levels[level] = levels.get(level, 0) + 1
#         modules[module] = modules.get(module, 0) + 1
#         if level == "ERROR":
#             error_times.append(time)
#         for word in message.split():
#             if word.startswith("user="):
#                 users.add(word[5:])

# print(f"\n{'Показатель':<12}|{'Значение':>8}")
# print("-" * 21)
# for name, count in list(levels.items()) + list(modules.items()):
#     print(f"{name:<12}|{count:>8}")
# print("Время ошибок:", ", ".join(error_times))
# print("Пользователи:", ", ".join(sorted(users)), f"(всего {len(users)})")
