#in this program we can learn how to call the parent class constructor from the child class

class P:
    a=20
    def __init__(self):
        self.b=39
        print('parent class constructor' )

    def m2(self):
        print('parent class method')


class C(P):
    def __init__(self):
        super().__init__()
        print('child class constructor')
        self.c=304
    def m1(self):
        print('child class method')
c=C()
print(c.a,c.b,c.c)
c.m1()
c.m2()