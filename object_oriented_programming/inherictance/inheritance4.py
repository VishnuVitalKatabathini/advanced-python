from wsgiref.validate import check_input


class Parent:
    a=20
    def m2(self):
        print('parent class method')

class Child(Parent):
    def m1(self):
        print('child class method')

c=Child()
print(c.a)
c.m2()
c.m1()