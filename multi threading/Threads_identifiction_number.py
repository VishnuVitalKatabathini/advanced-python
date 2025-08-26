from threading import *
import time
def test():
    print(current_thread().name)
    time.sleep(5)



t=Thread(target=test)

t.name='child'


print('no.of active threads ',active_count())

t.start()


print('no.of active threads ',active_count())


print(current_thread().name,'identification number:',current_thread().ident)


print(t.name,' thread identification number',t.ident)


time.sleep(10)


print(t,current_thread())


print('no.of active threads:',active_count())# here o/p is 1 since child thread is executed and ended immediately
