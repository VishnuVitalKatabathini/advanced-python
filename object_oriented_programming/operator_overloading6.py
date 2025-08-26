class Div:
    def __init__(self):
        self.x=20
    def __idiv__(self, other):
        return self.x/other.x

s=Div()
print(s/s)