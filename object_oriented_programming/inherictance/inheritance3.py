# 2.Inheritance(IS-A relationship)
class Parent:
    a=10
    def __init__(self):
        self.b=20
    def m1(self):
        print('parent class of instance method')
    @staticmethod
    def m2():
        print('parent class static method')
    @classmethod
    def m3(self):
        print('parent class class method')

class Child(Parent):
    pass
c=Child()
print(c.a)
print(c.b)
c.m1()
c.m2()
c.m3()