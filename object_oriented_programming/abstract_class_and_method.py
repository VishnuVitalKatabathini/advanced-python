#abstract class is implemented using the ABC class of abc module
from abc import *
class Test(ABC):
    def m1(self):
        print('abstract class')
a=Test()
a.m1()
