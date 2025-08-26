"""
we can access the static variable in various places
1.within the class using
  class_name,cls,self
2.from outside the class
  object_reference,class_name
"""
class Test:
    a=20
    def __init__(self):
        print('inside constructor')
        print(Test.a)
        print(self.a)
    def m1(self):
        print('inside the instance method')
        print(Test.a)
        print(self.a)
    @classmethod
    def m2(cls):

        print('inside the class method')
        print(cls.a)
        print(Test.a)
print('outside the class')
print(Test.a)
t=Test()
t.m1()
t.m2()
"""
modifying is also same as accesssing 
ad deleting will be like
from outside the class:-
del class_name.variable_name
within the class:-
using the cls or class_name
del class_name.variable_name
del cl.variable_name


"""
print(Test.__dict__)
del Test.a
print(Test.__dict__)