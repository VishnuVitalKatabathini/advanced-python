#in previous program we implement table2() and square() without threads concept
#now we are implementing same functions using the threads concept
from time import *
from threading import *
def table2(threadname):
    for i in range(1,10+1):
        sleep(1)
        print(i*2)
    print(threadname)

def square(threadname):
    for i in range(1,10+1):
        sleep(1)
        print(i*i)
    print(threadname)
begintime=time()
print(begintime)
t=Thread(target=table2,args=(current_thread().name,))
t2=Thread(target=square, args=(current_thread().name,))#we can also pass the arguments of the function
# if  arguments are taken by the function
t.start()
t2.start()

t.join()#main thread will wait until t thread completed its execution
t2.join()#main thread will wait until t2 thread completed its execution
endtime=time()
print(endtime)
print('total time =',endtime-begintime)