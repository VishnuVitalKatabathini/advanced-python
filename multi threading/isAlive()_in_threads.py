from threading import *
from time import *


def display():
    print(current_thread().name, 'started')
    sleep(5)
    print(current_thread().name, 'ended')


t1 = Thread(target=display, name='child-1')
t2 = Thread(target=display, name='child-2')


t1.start()
t2.start()
print(t1.name,'is alive;',t1.is_alive())
print(t2.name,'is alive',t2.is_alive())
sleep(10)
print(t1.name,'is alive;',t1.is_alive())
print(t2.name,'is alive',t2.is_alive())



