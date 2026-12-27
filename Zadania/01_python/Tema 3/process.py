import re

from extra_utils import *

print("--- 7 ---")
for text in ("Топот", "Шалаш", "Сыр", "Аргентина манит негра",
             "А роза упала на лапу Азора", "", "   "):
    print(repr(text), is_palindrome(text))
print("--- 8 ---")
print(word_stats("Тестирование это проверка ПО. Тестирование находит ошибки, "
                 "а ошибки стоят дорого."))
print("--- 9 ---")
for word in ("ПРИВЕТ", "Ёлка", "Яблоко"):
    code = caesar(word)
    print(word, "->", code, "->", caesar(code, -3))
print("--- 10 ---")
print(f"{1234567.891:,.2f}".replace(",", " ").replace(".", ","))
print(f"{0.256 * 100:.1f}".replace(".", ",") + " %")
print(f"{7:03}")
print(f"{255:#x}; {255:b}")
print(f"{'Мышь':<10}|{7500:>8}|")
print("--- 11 ---")
data = parse_orders(["101;Асель;Ноутбуки;420000", "102;Данияр;Мыши;9500",
                     "105;Данияр;Клавиатуры;18000", "109;Мадина;Мыши;7500"])
print(*data, sep="\n")
print("Сумма:", sum(d["сумма"] for d in data))
print("--- 12 ---")
for plate in ("123ABC02", "456XYZ14", "12ABC02", "123AB02", "123abc02",
              "123ABC21", "123ABC00", "123ABC2", ""):
    print(repr(plate), is_plate_valid(plate))
print("--- 13 ---")
for word in ("программирование", "Информатика", "Тестирование"):
    print(word, count_letters(word))
print("--- 14 ---")
for phone in ("+77012345678", "+77771234567"):
    print(mask_phone(phone))
for email in ("aidar@mail.kz", "madina@kaznu.edu.kz"):
    print(mask_email(email))
print("--- 15 ---")
for name in ("Иванов Айдар Серикович", "Касымова Айгерим",
             "  сатыбалдиева   мадина ", "Ермеков Данияр Асхатович", ""):
    print(repr(short_name(name)))
print("--- 16 ---")
for date in ("01.12.2026", "29.02.2026", "29.02.2028", "31.04.2026",
             "15.13.2026", "31.12.2026", ""):
    print(repr(date), convert_date(date) or "неверная дата")
print("--- 17 ---")
records, key_counts, endpoints = [], {}, []
with open("log.txt", encoding="utf-8") as file:
    for line in file:
        params = dict(re.findall(r"(\w+)=(\S+)", line))
        if params:
            records.append(params)
        for key in params:
            key_counts[key] = key_counts.get(key, 0) + 1
        if "endpoint" in params:
            endpoints.append(params["endpoint"])
print("Записей с параметрами:", len(records))
print(key_counts, endpoints)
print("--- 18 ---")
for text in ("aaabccdddd", "ЯЯЯЯммм", "abc", ""):
    code = rle_encode(text)
    print(repr(text), "->", repr(code), rle_decode(code) == text)
print("x5y2 ->", rle_decode("x5y2"))
