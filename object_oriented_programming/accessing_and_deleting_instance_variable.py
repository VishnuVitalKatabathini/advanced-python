"""
accessing instance variable
we can acces it within the class by using the self method
outside the class by using the object reference variable
"""
class Student:
    def __init__(self,name,pino):
        self.name=name
        self.rollno=pino
        print('accessing the instance variable in the constructor itself')
        print(self.name)
        print(self.rollno)
    def method1(self):
        print('accessing the instance variable in the instance method')
        print(self.name)
        print(self.rollno)

s=Student('vishnu',510)
s2=Student('shashidar',503)
s3=Student('prasad',504)
s.method1()
s2.method1()
s3.method1()
print('accessing the instance variable outside the class using the object reference')
print(s.name,s.rollno)
print(s2.name,s2.rollno)
print(s3.name,s3.rollno)

"""deleting the instance variable 
we can delete the instance variable within the class and outside the class
1.within the class
  del self.variable_name
2. outside the class
   del object_reference.variable_name
"""
print('deleting the instance variable outside the class ')
print(s.__dict__)
del s.rollno
print(s.__dict__)
print(s2.__dict__)#note :- the deleting the instance variable outside the class is related to the object reference variable
                  #if we delete the instance variable rollno for object s
                  # then it doesn't mean that it also deleted for other objects
                  #it is deleted only for that particular object referenced