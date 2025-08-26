
class Student:
    '''this is the demo for class object  and reference variable in python oops concept'''
    #the above we write in the single quotes ''' ''' is called doc string we can print it to the console as below
    print(__doc__)
    def __init__(self,rollno,name):
        self.rollno=rollno
        self.name=name

    def talk(self):
        print('hello my name is {0}'.format(self.name))
        print('my rollno is {0}'.format(self.rollno))

s=Student(100,'vishnu')
print(s.name)
print(s.rollno)
s.talk()

