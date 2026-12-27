import calendar
import re

from text_utils import normalize_name

ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
VOWELS = "аеёиоуыэюя"


def is_palindrome(text):
    letters = "".join(ch for ch in text.lower() if ch.isalnum())
    return letters != "" and letters == letters[::-1]


def word_stats(text):
    words = re.findall(r"\w+", text.lower())
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    top = sorted(counts.items(), key=lambda p: (-p[1], p[0]))[:2]
    return len(words), len(counts), top


def caesar(text, shift=3):
    result = ""
    for ch in text:
        low = ch.lower()
        if low in ALPHABET:
            new = ALPHABET[(ALPHABET.index(low) + shift) % 33]
            result += new.upper() if ch.isupper() else new
        else:
            result += ch
    return result


def parse_orders(lines):
    keys = ("номер", "клиент", "категория", "сумма")
    result = []
    for line in lines:
        item = dict(zip(keys, line.split(";")))
        item["сумма"] = int(item["сумма"])
        result.append(item)
    return result


def is_plate_valid(text):
    return (re.fullmatch(r"[0-9]{3}[A-Z]{3}[0-9]{2}", text) is not None
            and 1 <= int(text[-2:]) <= 20)


def count_letters(word):
    letters = [ch for ch in word.lower() if ch in ALPHABET]
    vowels = sum(ch in VOWELS for ch in letters)
    consonants = sum(ch not in VOWELS + "ъь" for ch in letters)
    return len(letters), vowels, consonants


def mask_phone(phone):
    return phone[:5] + "*" * (len(phone) - 9) + phone[-4:]


def mask_email(email):
    name, domain = email.split("@")
    return f"{name[0]}***{name[-1]}@{domain}"


def short_name(text):
    parts = normalize_name(text).split()
    if not parts:
        return ""
    return " ".join([parts[0]] + [p[0] + "." for p in parts[1:]])


def convert_date(text):
    match = re.fullmatch(r"(\d\d)\.(\d\d)\.(\d{4})", text)
    if not match:
        return None
    day, month, year = map(int, match.groups())
    if not (1 <= month <= 12 and year >= 1):
        return None
    if not 1 <= day <= calendar.monthrange(year, month)[1]:
        return None
    return f"{year:04}-{month:02}-{day:02}"


def rle_encode(text):
    result, i = "", 0
    while i < len(text):
        j = i
        while j < len(text) and text[j] == text[i]:
            j += 1
        result += f"{text[i]}{j - i}"
        i = j
    return result


def rle_decode(code):
    return "".join(ch * int(n) for ch, n in re.findall(r"(\D)(\d+)", code))
