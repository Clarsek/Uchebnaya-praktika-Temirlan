class Publication:
    def __init__(self, inv_no, title, year):
        self.inv_no = inv_no
        self.title = title
        self.year = year
        self.available = True

    def describe(self):
        return f"{self.inv_no}. {self.title} ({self.year})"


class Book(Publication):
    def __init__(self, inv_no, title, year, author, pages):
        super().__init__(inv_no, title, year)
        self.author = author
        self.pages = pages

    def describe(self):
        return f"{super().describe()}, автор: {self.author}, {self.pages} с."


class Magazine(Publication):
    def __init__(self, inv_no, title, year, issue_no):
        super().__init__(inv_no, title, year)
        self.issue_no = issue_no

    def describe(self):
        return f"{super().describe()}, выпуск № {self.issue_no}"


class Textbook(Book):
    def __init__(self, inv_no, title, year, author, pages, subject):
        super().__init__(inv_no, title, year, author, pages)
        self.subject = subject

    def describe(self):
        return f"{super().describe()}, предмет: {self.subject}"
