from datetime import date


def normalize_name(text):
    return " ".join(word.capitalize() for word in text.split())


def is_email_valid(email):
    if email.count("@") != 1 or " " in email or ".." in email:
        return False
    name, domain = email.split("@")
    return (name != "" and "." in domain
            and not domain.startswith(".") and not domain.endswith("."))


def normalize_phone(phone):
    digits = "".join(ch for ch in phone if ch.isdigit())
    if len(digits) == 10:
        return "+7" + digits
    if len(digits) == 11 and digits[0] in "78":
        return "+7" + digits[1:]
    raise ValueError("неверное количество цифр")


def parse_iin(iin):
    if len(iin) != 12 or not iin.isdigit():
        raise ValueError("ИИН должен содержать 12 цифр")
    code = int(iin[6])
    if code not in range(1, 7):
        raise ValueError("неверная седьмая цифра")
    century = {1: 1800, 2: 1800, 3: 1900, 4: 1900, 5: 2000, 6: 2000}[code]
    birthday = date(century + int(iin[0:2]), int(iin[2:4]), int(iin[4:6]))
    gender = "мужской" if code % 2 else "женский"
    return birthday, gender
