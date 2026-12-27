from publications import Publication, Book, Magazine, Textbook

book = Book("К-001", "Изучаем Python", 2023, "Э. Мэтиз", 512)
magazine = Magazine("Ж-001", "Мир технологий", 2025, 11)
textbook = Textbook("У-001", "Информатика. Базовый курс", 2024,
                    "коллектив авторов", 288, "Информатика")
for item in (book, magazine, textbook):
    print(item.describe())
print("isinstance(У-001, Book):", isinstance(textbook, Book))
print("isinstance(Ж-001, Book):", isinstance(magazine, Book))
print("issubclass(Textbook, Publication):", issubclass(Textbook, Publication))
print("MRO:", [c.__name__ for c in Textbook.__mro__])
