
class Student:
    '''in this we learn about the self reference variable'''

    def __init__(std,name,roll):# __init__() is called as the constructor
        print(id(std))
        print(type(std))
        std.name=name
        std.rollno=roll
        #the self is same like as the 'this' keyword in the java
        #the self reference variable always pointing to the current object
        #within in the python class to refer the current object we should use the self variable
        #the first argument to the constructor and the instance method should be self variable
        #by using self variable we can declare instance variables and the access the instance variables
        #we can give any name to refer to the current object instead of the self reference variable in the constructor or in the instance method
        #but we usually use 'self' as the first parameter argument to the constructor or the instance method
    def info(self):
        print('id of the self reference variable is {}'.format(id(self)))
        print(id(self.name))
        print(id(self.rollno))

s=Student('vishnu',23)
print('id of s reference variable is {}'.format(id(s)))
s.info()#here python virtual machine responsible to  provide the value for self argument and not required to provide explicitly
#here we observe that the address of the self reference variable and the address of the 's' reference variable is same