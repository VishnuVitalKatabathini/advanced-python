from threading import *
import time

def display():
    print(current_thread().name,'started')
    time.sleep(5)
    print(current_thread().name,'ended')


t1=Thread(target=display,name='child-1')
t2=Thread(target=display,name='child-2')
t3=Thread(target=display,name='child-3')

t1.start()
t2.start()
t3.start()
print('no.of active threads',active_count())


print(enumerate())
print(type(enumerate()))
l=enumerate()
for t in  l:
    print('thread name =',t.name)
    print('thread identification number =',t.ident)
    print()