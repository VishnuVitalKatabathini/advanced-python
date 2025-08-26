#how to get the name of the thread and set the name of the thread

from threading import *

print(current_thread().name)#current_thread().getName() was deprecated
current_thread().name='vishnu'#current_thread().setName() was deprecated
print(current_thread().name)
print((dir(Thread)))