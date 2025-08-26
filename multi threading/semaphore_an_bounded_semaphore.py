from threading import *
s=Semaphore(3)
s.acquire()
s.acquire()
s.acquire()
s.release()
s.release()
s.release()
s.release()
##but in bounded semaphore this can't work
s=BoundedSemaphore(3)
s.acquire()
s.acquire()
s.release()
s.release()
#s.release()# error: Semaphore released too many times