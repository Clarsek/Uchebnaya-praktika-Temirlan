from text_utils import normalize_name, is_email_valid, normalize_phone, parse_iin

print(normalize_name("  иВАНОВ   аЙдар   сЕРИКОВИЧ "))
for email in ("aidar@mail.kz", "a.b@kaznu.edu.kz", "aidar@@mail.kz", "aidar@mail",
              "@mail.kz", "ai dar@mail.kz", "aidar@mail..kz"):
    print(email, "->", "верно" if is_email_valid(email) else "неверно")
for phone in ("8 (701) 234-56-78", "+7 777 123 45 67", "7071112233",
              "+7(705)9998877", "87012345"):
    try:
        print(phone, "->", normalize_phone(phone))
    except ValueError as error:
        print(phone, "-> ошибка:", error)
for iin in ("040315500123", "880927400456", "990101300789", "010712600321",
            "04031550012", "04031550012A", "041315500123", "050230500123"):
    try:
        birthday, gender = parse_iin(iin)
        print(iin, "->", birthday, gender)
    except ValueError as error:
        print(iin, "-> ошибка:", error)

levels, modules, error_times, users = {}, {}, [], set()
with open("log.txt", encoding="utf-8") as file:
    for line in file:
        day, time, level, module, message = line.strip().split(" ", 4)
        module = module.rstrip(":")
        levels[level] = levels.get(level, 0) + 1
        modules[module] = modules.get(module, 0) + 1
        if level == "ERROR":
            error_times.append(time)
        for word in message.split():
            if word.startswith("user="):
                users.add(word[5:])

print(f"\n{'Показатель':<12}|{'Значение':>8}")
print("-" * 21)
for name, count in list(levels.items()) + list(modules.items()):
    print(f"{name:<12}|{count:>8}")
print("Время ошибок:", ", ".join(error_times))
print("Пользователи:", ", ".join(sorted(users)), f"(всего {len(users)})")
