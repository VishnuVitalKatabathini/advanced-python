import time
class Test:
    def __init__(self):
        print('object initialization....')

    def __del__(self):#destructor it will perform cleanup activities
        print("fulfilling the  last wish and performing cleanup activities....")

t1=Test()
t1=None
time.sleep(5)
print('program ended')
