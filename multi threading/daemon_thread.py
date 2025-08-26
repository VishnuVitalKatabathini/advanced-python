from threading import *
from time import sleep

mt=current_thread()
print(mt.daemon)
#daemon thread is the thread which is executed in the background
# it's main purpose is to provide support for the non-daemon thread

#note:- once the thread execution is started we cannot change the nature of the thread
      #  i.e. once thread started we cannot change daemon nature of active thread
#changing the normal thread into a daemon thread

# the daemon nature wil we inherited from parent to child thread

def  job():
    print('daemon thread execution')
    sleep(10)

t=Thread(target=job)
print(t.daemon)#False since, parent thread(main thread) is non-daemon thread.
t.daemon=True
print(t.daemon)#true, here we set the non-daemon thread to the daemon thread before it's execution
t.start()