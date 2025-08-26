from time import *

def table2():
    for i in range(1,10+1):
        sleep(1)
        print(i*2)
def square():
    for i in range(1,10+1):
        sleep(1)
        print(i*i)

begintime=time()
print(begintime)
table2()
square()
endtime=time()
print(endtime)
print('total time =',endtime-begintime)
#this is the program that does not implement thread and time it takes to finish the program is 20seconds