#inter thread communication  by using Queue object
#Queue is a class which is present in queue module



from threading import *
from time import *
from random import *
from queue import *
def producer(q):
    while True:
        item=randint(1,100)
        print('producer producing the item ',item)
        q.put(item)
        print('producer giving the notification')
        sleep(5)
def consumer(q):
    while True:
        print('consumer waiting for the updation ')
        print('consumer consuming the item ',q.get())
        sleep(5)

q=Queue()
t1=Thread(target=consumer,args=(q,))
t2=Thread(target=producer,args=(q,))
t1.start()
t2.start()