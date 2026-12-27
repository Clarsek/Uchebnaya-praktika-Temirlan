from dataclasses import dataclass

from library import Book, Reader


def attempt(title, action):
    try:
        result = action()
        print(title, "->", "выполнено" if result is None else result)
    except (ValueError, AttributeError) as error:
        print(title, "->", type(error).__name__)


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("сумма должна быть больше нуля")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            raise ValueError("недопустимая сумма")
        self.__balance -= amount


class Rectangle:
    def __init__(self, a, b):
        self.a, self.b = a, b

    @property
    def area(self):
        return self.a * self.b


class Temperature:
    def __init__(self, celsius=0):
        self.celsius = celsius

    @property
    def celsius(self):
        return self.__celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("ниже абсолютного нуля")
        self.__celsius = value

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9


class Library:
    def __init__(self, items):
        self.__items = list(items)

    @property
    def items(self):
        return tuple(self.__items)


@dataclass(frozen=True)
class Money:
    amount: int
    currency: str


print("--- 7 ---")
reader = Reader("Р-101", "  Айгерим Касымова  ")
print(repr(reader.name))
for value in ("   ", ""):
    attempt(f"name={value!r}", lambda: setattr(reader, "name", value))

print("--- 8 ---")
book = Book("К-001", "Изучаем Python", "Э. Мэтиз", 2023)
attempt('rename("")', lambda: book.rename(""))
attempt("rename(3-е издание)",
        lambda: book.rename("Изучаем Python, 3-е издание"))
print(book.title)
attempt('title = "X"', lambda: setattr(book, "title", "X"))
attempt("rename(101 символ)", lambda: book.rename("а" * 101))

print("--- 9 ---")
account = BankAccount(10000)
attempt("deposit(-5)", lambda: account.deposit(-5))
attempt("withdraw(12000)", lambda: account.withdraw(12000))
account.withdraw(4000)
print("Баланс:", account.balance)
account.deposit(2500)
print("Баланс:", account.balance)
attempt("balance = 1", lambda: setattr(account, "balance", 1))
print("Баланс:", account.balance)

print("--- 10 ---")
rect = Rectangle(6, 4)
print(rect.area)
rect.a = 7
print(rect.area)
attempt("area = 10", lambda: setattr(rect, "area", 10))

print("--- 11 ---")
t = Temperature(25)
print(t.fahrenheit)
t.fahrenheit = 212
print(t.celsius)
attempt("celsius = -300", lambda: setattr(t, "celsius", -300))

print("--- 12 ---")
library = Library(f"Издание {i}" for i in range(1, 8))
before = len(library.items)
attempt("items.append", lambda: library.items.append("x"))
print(before, len(library.items))

print("--- 13 ---")
money = Money(100, "KZT")
attempt("amount = 5", lambda: setattr(money, "amount", 5))
print(money == Money(100, "KZT"), hash(money) == hash(Money(100, "KZT")))

print("--- 14 ---")
book._note = "заметка"
print(vars(book))
print(book._note)
attempt("book.__year", lambda: book.__year)
