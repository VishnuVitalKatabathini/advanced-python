class test:
    """note:- python will not support constructor overloading"""
    def __init__(self):
        print('no-arg constructor ')
    def __init__(self,x):
        print('one - arg constructor')

t1=test()#will throw an error like "test.__init__() missing 1 required positional argument: 'x' "
t2=test(20)