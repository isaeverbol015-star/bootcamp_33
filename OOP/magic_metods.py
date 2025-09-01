class Book:
    def __init__(self, books, author):
        self.books = books
        self.author = author

    def __str__(self):
        return f'Author in book: {self.author}, book {self.books}'

    def __len__(self):
        return len(self.books)

b = Book(['SANJAR,','1 - LOVE'],['SANJAR,',' ERBOL'])
print(b)
print(len(b))