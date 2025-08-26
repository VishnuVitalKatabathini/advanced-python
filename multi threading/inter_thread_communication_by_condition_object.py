#inter thread communication by condition object

from threading import *
from time import *
from random import *
items=[]
def producer(c):
    while True:
        c.acquire()
        item=randint(1,100)
        print('producer producing the item ',item)
        items.append(item)
        print('producer giving the notification')
        c.notify()
        c.release()
        sleep(5)

def consumer(c):
    while True:
        c.acquire()
        print('consumer waiting for updation')
        c.wait()
        print('consumer cunsuming the item',items.pop())
        c.release()
        sleep(5)

c=Condition()
t1=Thread(target=consumer,args=(c,))
t2=Thread(target=producer,args=(c,))
t1.start()
t2.start()
