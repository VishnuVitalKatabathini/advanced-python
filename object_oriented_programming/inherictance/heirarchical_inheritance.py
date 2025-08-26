class P:
    def m1(self):
        print('parent method')
class C(P):
    def m2(self):
        print('child method 1')
class C2(P):
    def m3(self):
        print('child method 2')
class C3(P):
    def m4(self):
        print('child method 3')

c1=C()
c2=C2()
c3=C3()
c1.m1()
c2.m1()
c3.m1()