#creating the thread without extending the thread class

from threading import *
class Mythread:
    def m1(self):
        for i in range(10):
            print(i*7)
        print(current_thread().name)

m=Mythread()
t=Thread(target=m.m1)#creating the thread
t.start()
for i in range(10):
    print(i*5)
print(current_thread().name)