"""
local variables are the method level variables we should not use self,cls,classname to declare global variables
global variables
we can declare global variables outside the class or inside the class or in any place using the global keyword

"""
x=20#global variable
class test:
    global a
    a=750
    def __init__(self):
        global y
        y=100#global variable
        print('y=',y)


    def m1(self):
        global z
        z=340
        print('x=',x)

t=test()
t.m1()
print('a=',a)
print('y=',y)
print('x=',x)
print('z=',z)
#all these above are the global variables declared
# in different places using global keyword in side the class and the method except outside the class
def avg():
    global b
    b=300
avg()
print(b)#global variable declared inside the method using global keyword