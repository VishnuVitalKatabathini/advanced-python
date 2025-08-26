#creating the thread by extending the thread class
from threading import *

class Mythread(Thread):
    def run(self):
        for i in range(10):
            print(i)
        print(current_thread().name)

t=Mythread()
t.start()
for i in range(10):
    print(i+i)
print(current_thread().name)
