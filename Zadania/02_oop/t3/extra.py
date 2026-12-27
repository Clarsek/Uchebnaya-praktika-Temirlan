from publications_v2 import Publication, Book, Magazine, Textbook, Reader


class Employee:
    def __init__(self, name, base):
        self.name, self.base = name, base

    def salary(self):
        return self.base


class Teacher(Employee):
    def __init__(self, name, base, hours):
        super().__init__(name, base)
        self.hours = hours

    def salary(self):
        return super().salary() + self.hours * 2500


class Admin(Employee):
    def __init__(self, name, base, bonus):
        super().__init__(name, base)
        self.bonus = bonus

    def salary(self):
        return super().salary() + self.bonus


print("--- 8 ---")
staff = [Employee("Сотрудник", 120000), Teacher("Преподаватель", 150000, 20),
         Admin("Администратор", 180000, 30000)]
for person in staff:
    print(person.name, person.salary())
print("Фонд:", sum(p.salary() for p in staff))

print("--- 9 ---")


class A:
    def __init__(self):
        super().__init__()
        print("A")


class B(A):
    def __init__(self):
        super().__init__()
        print("B")


class C(B):
    def __init__(self):
        super().__init__()
        print("C")


C()
print([k.__name__ for k in C.__mro__])

print("--- 10 ---")


def diamond():
    class A:
        def hello(self):
            return "A"

    class B(A):
        pass

    class C(A):
        def hello(self):
            return "C"

    class D(B, C):
        pass

    print([k.__name__ for k in D.__mro__])
    print(D().hello())


diamond()

book = Book("К-001", "Изучаем Python", 2023, "Э. Мэтиз", 512)
textbook = Textbook("У-001", "Информатика. Базовый курс", 2024,
                    "коллектив авторов", 288, "Информатика")
magazine = Magazine("Ж-001", "Мир технологий", 2025, 11)
print("--- 11 ---")
print(book.to_json())
print("--- 12 ---")
for item in (book, magazine, textbook):
    print(item.describe())
print("--- 13 ---")
try:
    Publication("X", "X", 2026)
except TypeError:
    print("Publication(): TypeError")
print(book.loan_days())
print("--- 14 ---")
catalog = [book, textbook, magazine,
           Magazine("Ж-002", "Мир технологий", 2025, 12)]
catalog += [Book(f"К-00{i}", "Книга", 2022, "Автор", 100) for i in (2, 3, 4)]
print(sum(isinstance(x, Publication) for x in catalog),
      sum(isinstance(x, Book) for x in catalog),
      sum(type(x) is Book for x in catalog),
      sum(isinstance(x, Magazine) for x in catalog),
      sum(isinstance(x, Textbook) for x in catalog))
reader = Reader("Р-101", "Айгерим Касымова")
print("Читатель берёт любое издание:", reader.take(magazine), reader.take(book))
print("--- 16 ---")
print(Book.LOAN_DAYS, Textbook.LOAN_DAYS)
textbook.LOAN_DAYS = 21
print(textbook.LOAN_DAYS, Textbook.LOAN_DAYS)
del Textbook.LOAN_DAYS
print(Textbook.LOAN_DAYS)
