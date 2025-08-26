"""
in multi threading while implementing lock concept in our program
we must create an object to the Lock class,
 then we use the lock object by
using the acquire method and release the lock ofter usage by using release method

but if we forget to release the lock after the usage of lock is finished ,
still lock is acquired and not giving chance to execute other threads and keeping them in infinite time loop
therefore this is not a good practice to implement the lock

instead we can implement the lock where lock acquire and release method are implicitly implemented
this can be done by using 'with' :keyword
here is the example
"""
from msvcrt import locking
from threading import *
from time import *
l=Lock()
def wish(name):
    with l:
        for i in range(10):
            print('good morning',end=' ')
            sleep(5)
            print(name)

t1=Thread(target=wish,args=('vishnu',))
t2=Thread(target=wish,args=('vital',))
t3=Thread(target=wish,args=('katabathini',))
t1.start()
t2.start()
t3.start()