class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def info(self):
        return f"Название: {self.title}, Автор: {self.author}"


book = Book("Война и мир", "Л. Толстой",)
print(book.info())