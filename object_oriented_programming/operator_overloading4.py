class Book:
    def __init__(self, pages):
        self.pages = pages
    def __str__(self):
        return str(self.pages)
    def __add__(self, other):
        total= self.pages + other.pages
        b=Book(total)
        return b #RETURNS OBJECT TYPE BOOK



b1 = Book(100)
b2 = Book(200)
b3 = Book(300)
b4=Book(400)
print(b1 + b2+b3+b4)#---> b=b1+b2--->b=b+b3--->b=b+b4 this is the working principle