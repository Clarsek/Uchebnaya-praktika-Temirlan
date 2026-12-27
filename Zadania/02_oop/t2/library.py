CURRENT_YEAR = 2026


class Book:
    def __init__(self, inv_no, title, author, year):
        self._inv_no = inv_no
        self.__title = title
        self.author = author
        self.year = year                   # проверка через сеттер
        self.available = True

    @property
    def inv_no(self):                      # только чтение
        return self._inv_no

    @property
    def title(self):
        return self.__title

    def rename(self, new_title):
        if not 1 <= len(new_title) <= 100:
            raise ValueError("Длина названия от 1 до 100 символов")
        self.__title = new_title

    @property
    def year(self):
        return self.__year

    @year.setter
    def year(self, value):
        if not 1500 <= value <= CURRENT_YEAR:
            raise ValueError(f"Год должен быть от 1500 до {CURRENT_YEAR}")
        self.__year = value

    def borrow(self):
        if not self.available:
            return False
        self.available = False
        return True


class Reader:
    MAX_BOOKS = 3

    def __init__(self, ticket_no, name):
        self.ticket_no = ticket_no
        self.name = name
        self.__borrowed = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Имя не может быть пустым")
        self.__name = value

    def borrowed_list(self):
        return self.__borrowed.copy()      # возвращается копия

    def take(self, book):
        if len(self.__borrowed) >= self.MAX_BOOKS or not book.borrow():
            return False
        self.__borrowed.append(book)
        return True
