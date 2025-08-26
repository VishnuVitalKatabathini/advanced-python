from threading import *
from time import *
"""
 Thread synchronization using 1.Lock 2. RLock 3. semaphore
"""
l=Lock()#Lock() is a class creating the object to the lock class globally
def wish(name):
    l.acquire()
    for i in range(10):
        print('good morning :',end='')
        sleep(1)
        print(name)
    l.release()

t1=Thread(target=wish,args=('vishnu',))
t2=Thread(target=wish,args=('vital',))

t3=Thread(target=wish,args=('bhuvi',))
t4=Thread(target=wish,args=('bumrah',))



t1.start()

t2.start()
t3.start()
t4.start()
t1.join()
print(t1.is_alive())