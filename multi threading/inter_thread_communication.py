#Inter thread communication using Event class
from threading import *
from time import *
e=Event()
def consumer():
    print('consumer thread waiting for the updation......')
    e.wait()
    print('consumer thread get notification and consuming items.......')

def producer():
    sleep(5)
    print('producer thread producing items.....')
    print('producer thread giving notification by setting event')
    e.set()


t1=Thread(target=consumer)
t2=Thread(target=producer)
t1.start()
t2.start()
