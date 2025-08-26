class Book:
    def __init__(self, pages):
        self.pages = pages
    def __str__(self):# is internally called if we trying to print the book reference variable
        return str(self.pages)
    #or
    def __add__(self, other):
        return self.pages + 0


b1 = Book(100)
b2 = Book(200)
b3 = Book(300)
print(b1)
print(b1 + 0)