class Test:
    def m1(cls,self):
        cls.x=self
        print(self)
        print(cls.x,self)

s=Test()
s.m1('vishnu')

