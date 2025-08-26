from threading import *
from time import *


def display():
    for i in range(10):
        print('seeta thread')
        sleep(3)


t1 = Thread(target=display, name='child-1')
t1.start()
t1.join(10)
for i  in range(10):
    print('rama thread')




