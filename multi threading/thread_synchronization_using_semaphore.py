from threading import *
from time import *
s=Semaphore(5)#or s=Semaphore() works like the Lock concept
def wish(name):
    s.acquire()
    for i in range(10):
         print('good morning ',end='')
         sleep(2)
         print(name)
    s.release()
t1=Thread(target=wish,args=('virat',))
t2=Thread(target=wish,args=('dhoni',))
t3=Thread(target=wish,args=('rohit',))
t4=Thread(target=wish,args=('pandya',))
t5=Thread(target=wish,args=('bhuvi',))
t1.start()
t2.start()
t3.start()
t4.start()
t5.start()


