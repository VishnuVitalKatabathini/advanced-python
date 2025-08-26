class student:
    """3 types of variables are allowed inside python class
      1.instance variables/object level variables
      2.static variables/class level variables
      3.local variables/method level variables"""
    cname='jntuhces'#this is a static variable
    def __init__(self):
        self.name='vishnu'
        self.rollno='510'
        #these above variables are the instance variables
        vx=897#local variable

    def display(self):
        x=20#local variables
        y=30#local variables
        #the above variables are the local variables which are declared inside the method
        print('local variable-',x)
        print(self.cname)

s=student()
print("static variables -",s.cname)
print("instance variables -",s.name)
s.display()