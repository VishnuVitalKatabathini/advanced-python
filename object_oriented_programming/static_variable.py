"""
static variable or class level variable
for all objects a single copy maintained at class level of common values
we can declare static variable in various places
1.within the class directly but from outside of any method
2.inside constructor by using class_name
3.inside instance method by using class_name
4.inside class method by using class_name or 'cls'(same like self)
5.inside the static method by using the class_name
6.outside the class by using the class_name

"""

class Test:
    #1.within the class outside  any method
    a=10
    print(a)#will print by the time constructor is called
    #2 inside the constructor
    def __init__(self):
        print('inside the constructor')
        Test.b=20
        print(Test.b)
    #3. inside the instance method
    def m1(self):
        print('inside the instance method')
        Test.c=30
        print(Test.c)

    #4.inside the class method
    @classmethod #this is a decorator in python
    def m2(cls):
        print('inside the class method')
        Test.d=40
        cls.e=50
        print(cls.d)
        print(Test.e)
        print(cls.e)

    #5.inside the static method
    @staticmethod
    def m3():
        print('inside the static method')
        Test.f=60
        print(Test.f)
    print(a)

t=Test()
#6.outside the class using the classname
Test.g=70
t.m1()
t.m2()
t.m3()
print('outside the class method by  using the class name')
print(Test.a)
print(Test.g)
print(Test.c)