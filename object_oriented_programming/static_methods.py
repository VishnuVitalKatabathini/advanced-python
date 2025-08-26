class Test:
    def m1():
        print('this is a method of which?')

Test.m1()#it will not give error because it is treated as static method since we are calling it with the class name
t=Test()
t.m1()#now it will give error since we are calling it with the object reference and treated as instance method but
#instance method will take atleast one positional argument to hold current object that is provided by python virtual machine

#note:- @statcimethod is not mandatory to declare the static methods

class Test2:
    def m1(x):
        print('method',x)

t=Test2()
t.m1(20)#it will give error because it is not takeing any argument from the user
# only one argument it is taking and that is provided by the python virtual machine(pvm)