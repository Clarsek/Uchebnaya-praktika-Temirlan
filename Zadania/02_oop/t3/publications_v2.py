import json
from abc import ABC, abstractmethod


class JsonMixin:
    def to_json(self):
        data = {"inv_no": self.inv_no, "title": self.title, "year": self.year}
        return json.dumps(data, ensure_ascii=False)


class Publication(JsonMixin, ABC):
    def __init__(self, inv_no, title, year):
        self.inv_no = inv_no
        self.title = title
        self.year = year
        self.available = True

    @abstractmethod
    def loan_days(self):
        """Срок выдачи в днях."""

    def describe(self):
        return f"{self.inv_no} «{self.title}» ({self.year})"


class Book(Publication):
    LOAN_DAYS = 14

    def __init__(self, inv_no, title, year, author, pages):
        super().__init__(inv_no, title, year)
        self.author = author
        self.pages = pages

    def loan_days(self):
        return self.LOAN_DAYS

    def describe(self):
        return f"{super().describe()}, автор {self.author}, {self.pages} с."


class Magazine(Publication):
    LOAN_DAYS = 7

    def __init__(self, inv_no, title, year, issue_no):
        super().__init__(inv_no, title, year)
        self.issue_no = issue_no

    def loan_days(self):
        return self.LOAN_DAYS

    def describe(self):
        return f"{super().describe()}, выпуск № {self.issue_no}"


class Textbook(Book):
    LOAN_DAYS = 30

    def __init__(self, inv_no, title, year, author, pages, subject):
        super().__init__(inv_no, title, year, author, pages)
        self.subject = subject

    def describe(self):
        return f"{super().describe()}, предмет «{self.subject}»"


class Reader:
    def __init__(self, ticket_no, name):
        self.ticket_no = ticket_no
        self.name = name
        self.borrowed = []

    def take(self, publication):        # любое издание
        if not publication.available:
            return False
        publication.available = False
        self.borrowed.append(publication)
        return True
