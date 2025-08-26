"""
the class which is declared inside the another class is called inner class
without existing one type of object if there is no chance of existing another type of object then we should go for inner class
without existing outer class object there is no chance of existing inner class object .
inner class object always associated with outer class object
"""
class Outer:
    def __init__(self):
        print('outer class object creation...')
    class Inner:
        def __init__(self):
            print('inner class object creation...')
        def m1(self):
            print('inner class method')
    def m2(self):
        print('outer class method')

o=Outer()
o.m2()
i=o.Inner()
i.m1()
o.Inner().m1()#also call like this
#or
i=Outer().Inner()
i.m1()
Outer().Inner().m1()


