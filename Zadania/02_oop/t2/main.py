from library import Book, Reader

book = Book("К-001", "Изучаем Python", "Э. Мэтиз", 2023)
for value in (2027, 1499, 1500, 2026):
    try:
        book.year = value
        print(f"year = {value}: допустимо")
    except ValueError as error:
        print(f"year = {value}: ValueError: {error}")

try:
    book.inv_no = "К-999"
except AttributeError:
    print("AttributeError: инвентарный номер изменить нельзя")

reader = Reader("Р-101", "Айгерим Касымова")
copy = reader.borrowed_list()
copy.append(book)
print("Книг у читателя после изменения копии:", len(reader.borrowed_list()))

books = [Book(f"К-00{i}", "Книга", "Автор", 2020) for i in range(1, 5)]
print([reader.take(b) for b in books])
print("Книг на руках:", len(reader.borrowed_list()))
print("book._Book__year =", book._Book__year)
