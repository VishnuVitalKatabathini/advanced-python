class student:
    """instance variable:-
        instance variables are the object level variable
        for every object the separate copy of instance variable will be created and
        the value of the variable will be varied from  object to object
        -->we can declare instance variable in different places
        1.inside the constructor
        2.inside the instance method
        3.outside from the class using the reference variable
        """
    #1.inside the constructor
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno
    #2.inside the instance method
    def details(self):
        self.marks=90


s=student('vishnu',67)
print(s.__dict__)#will print the instance variable and its value in key:value pair
s.details()
print(s.__dict__)
#3. outside the class using the reference variable
s.age=21
print(s.__dict__)