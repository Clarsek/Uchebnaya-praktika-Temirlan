from library import Book, Reader

books = [
    Book("К-001", "Изучаем Python", "Э. Мэтиз", 2023),
    Book("К-002", "Изучаем Python (в 2 томах)", "М. Лутц", 2022),
    Book("К-003", "Тестирование программного обеспечения", "С. Куликов", 2021),
    Book("К-004", "Изучаем Arduino", "Дж. Блум", 2020),
]
reader = Reader("Р-101", "Айгерим Касымова")


def show(step, result):
    print(f"Шаг {step}: {result}; на руках:",
          [b.inv_no for b in reader.borrowed],
          "доступны:", [b.inv_no for b in books if b.available])


print("Возраст К-001:", books[0].age(2026), " К-004:", books[3].age(2026))
show(1, reader.take(books[0]))
show(2, reader.take(books[1]))
show(3, reader.take(books[0]))
show(4, reader.return_book(books[0]))
show(5, reader.take(books[2]))
print("Book.total_created =", Book.total_created)
