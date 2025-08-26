#traffic signal example
from threading import *
from time import *

e=Event()
def trafficPolice():
    while True:
        sleep(10)
        print('traffic police giving green signal')
        e.set()
        sleep(20)
        print('traffic police giving RED signal')
        e.clear()

def driver():
    num=0
    while True:
        print('drivers waiting for GREEN signal')
        e.wait()
        print('traffic signal is GREEN .. vehicles can move.....')
        while e.is_set():
            num=num+1
            print('vehicle number:',num,'crossing the signal')
            sleep(1)
        print('traffic signal is RED .. drivers  have to wait')

t1=Thread(target=trafficPolice)
t2=Thread(target=driver)
t1.start()
t2.start()
