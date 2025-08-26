#members of one class inside another class
"""
1. by using composition(has-a relationship)\
2. by using Inheritance(Is-A relationship)
"""
class Engine:
    b=10#static variable
    def __init__(self):
        self.a=20
    def m1(self):
        print('engine specific functionality')

class Car:
    def __init__(self):
        self.engine=Engine()
    def m2(self):
        print(self.engine.a)
        print(self.engine.b)
        self.engine.m1()
c=Car()
c.m2()