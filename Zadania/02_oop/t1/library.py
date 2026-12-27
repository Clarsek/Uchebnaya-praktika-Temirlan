class Book:
    total_created = 0                      # атрибут класса

    def __init__(self, inv_no, title, author, year):
        self.inv_no = inv_no
        self.title = title
        self.author = author
        self.year = year
        self.available = True
        Book.total_created += 1

    def age(self, current_year):
        return current_year - self.year

    def info(self):
        return f"{self.inv_no}. {self.author}. {self.title} ({self.year})"

    def borrow(self):
        if not self.available:
            return False
        self.available = False
        return True

    def give_back(self):
        if self.available:
            return False
        self.available = True
        return True


class Reader:
    def __init__(self, ticket_no, name):
        self.ticket_no = ticket_no
        self.name = name
        self.borrowed = []

    def count(self):
        return len(self.borrowed)

    def has_book(self, inv_no):
        return any(book.inv_no == inv_no for book in self.borrowed)

    def take(self, book):
        if not book.borrow():
            return False
        self.borrowed.append(book)
        return True

    def return_book(self, book):
        if book not in self.borrowed:
            return False
        book.give_back()
        self.borrowed.remove(book)
        return True


class Library:
    def __init__(self):
        self.books = {}

    def add(self, book):
        self.books[book.inv_no] = book

    def find(self, inv_no):
        return self.books.get(inv_no)

    def available(self):
        return sorted(n for n, b in self.books.items() if b.available)
