from library import Book, Reader, Library

books = [
    Book("К-001", "Изучаем Python", "Э. Мэтиз", 2023),
    Book("К-002", "Изучаем Python (в 2 томах)", "М. Лутц", 2022),
    Book("К-003", "Тестирование программного обеспечения", "С. Куликов", 2021),
    Book("К-004", "Изучаем Arduino", "Дж. Блум", 2020),
]
print("--- 7 ---")
for book in books:
    print(book.info())

print("--- 8, 9 ---")
library = Library()
for book in books:
    library.add(book)
reader = Reader("Р-101", "Айгерим Касымова")
steps = [(reader.take, "К-001"), (reader.take, "К-002"), (reader.take, "К-001"),
         (reader.return_book, "К-001"), (reader.take, "К-003")]
for number, (action, inv_no) in enumerate(steps, 1):
    action(library.find(inv_no))
    print(f"Шаг {number}: count={reader.count()}",
          f"К-001={reader.has_book('К-001')}",
          f"К-002={reader.has_book('К-002')}",
          f"К-003={reader.has_book('К-003')}")
print("Доступны:", library.available())
print("find(К-999):", library.find("К-999"))


class Student:
    def __init__(self, fio, group):
        self.fio = fio
        self.group = group
        self.grades = []

    def add_grade(self, grade):
        if grade not in (1, 2, 3, 4, 5):
            return False
        self.grades.append(grade)
        return True

    def average(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0.0


class Rectangle:
    def __init__(self, a, b):
        self.a, self.b = a, b

    def area(self):
        return self.a * self.b

    def perimeter(self):
        return 2 * (self.a + self.b)

    def is_square(self):
        return self.a == self.b


class BankAccount:
    def __init__(self, owner, balance):
        self.owner, self.balance = owner, balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True


class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def distance_to(self, other):
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5


print("--- 11 ---")
student = Student("Касымова Айгерим", "ПО-41")
print([student.add_grade(g) for g in (5, 4, 4, 5, 3, 6)])
print(len(student.grades), student.average(), Student("X", "Y").average())
print("--- 12 ---")
for a, b in ((6, 4), (5, 5)):
    r = Rectangle(a, b)
    print(a, b, r.area(), r.perimeter(), r.is_square())
print("--- 13 ---")
account = BankAccount("Айгерим", 10000)
account.deposit(5000)
print(account.balance)
print(account.withdraw(20000), account.balance)
print(account.withdraw(15000), account.balance)
print("--- 14 ---")
for p, q in (((0, 0), (3, 4)), ((1, 1), (4, 5)), ((-2, 3), (2, -3))):
    print(p, q, f"{Point(*p).distance_to(Point(*q)):.2f}")
