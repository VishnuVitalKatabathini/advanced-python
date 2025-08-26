# this program is to count the total reference variable to the object
import sys


class Test:
    def __init__(self):
        print('constructor execution..')
    def __del__(self):
        print('destructor execution...')

t1=Test()
t2=t1
t3=t2
t4=t3
t5=Test()
print(sys.getrefcount(t5))
print(sys.getrefcount(t1))