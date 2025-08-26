class P:
    def __init__(self):
        print('parent constructor')
    def m1(self):
        print('parent instance method')
    @classmethod
    def m2(cls):
        print('parent class method')
    @staticmethod
    def m3():
        print('parent static method')

class C(P):
    def __init__(self):
        super().__init__()
        super().m1()
        super().m2()
        super().m3()
    def m4(self):
        super().__init__()
        super().m1()
        super().m2()
        super().m3()

   #@staticmethod
    '''
    def m5():
        print('super()  with static method')
        super().__init__()
        super().m1()
        super().m2()
        super().m3()
    '@classmethod'
    def m6(cls):
        super().__init__()
        super().m1()
        super().m2()
        super().m3()
        
        
        'the super() with @staticmethod and @classmethod will not work it only works with instance  method'
    '''




c=C()
c.m4()
#c.m6()