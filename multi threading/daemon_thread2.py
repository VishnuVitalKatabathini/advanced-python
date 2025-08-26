
from threading import *
from time import *

def job():
    for i in range(10):
        print('lazy thread')
        sleep(2)

t1=Thread(target=job)
t1.daemon=True
t1.start()
sleep(10)
print('end of main thread')


