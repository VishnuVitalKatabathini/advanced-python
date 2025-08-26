import time
class Test:
    def __init__(self):
        print('constructor execution..')
    def __del__(self):
        print('destructor execution....')
t1=Test()
t2=t1
t3=t2
del t1
print('object not yet destroyed after deleting t1')
time.sleep(5)
del t2
print('still ojbect not yet destroyed after deleting t2 also')
time.sleep(5)
del t3
print('we are trying to delete the last reference.'
      ' after deleting the t3 reference variable, the destruction immediately executed')
time.sleep(5)
print('end of our program')

lst=[Test(),Test(),Test()]
time.sleep(5)
print('the list object is no longer is required')
del lst
time.sleep(5)
print('end of program')