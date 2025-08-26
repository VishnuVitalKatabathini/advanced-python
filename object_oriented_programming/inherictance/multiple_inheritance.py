class P:
    def m1(self):
        print('parent method ')
class P2:
    def m1(self):
        print('parent method 2')
    def m2(self):
        print('m3 method')
class C(P,P2):
    #here in multiple inheritance if there are same method in more than one parent class,
    # then pvm(python virtual machine) will consider the order of the class inherited
    # i.e. here class C(P,P2) then m1()of P will executed where order is P then after P2
    pass
class C2(P2,P):#here order is P2 then P then m1() of P2 will executed
    pass

c=C()
c.m1()
c.m2()

c1=C2()
c1.m1()
