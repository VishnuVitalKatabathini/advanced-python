from threading import *
#creating thread without i=using any class
def display():
    for i in range(10):
        print('child \n')
    print(current_thread().name)
t=Thread(target=display)#creation of the thread object to execute display
t.start()
t2=Thread(target=display)
t2.start()
for i in range(10):
    print('parent')
print(current_thread().name)
