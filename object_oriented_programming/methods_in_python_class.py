class student:
    """there are 3 types of methods allowed in python class
    1.instance method/object related
    2.class methods/class related
    3.static methods/utility methods
    """
    cname='jntuh'
    def __init__(self):
        self.name='vishnu'
        self.rank=230000
    #instance method
    def display(self):
        print(self.name)
        print(self.rank)
        print("instance methods")

    #class method
    @classmethod
    def getcname(cls):#class method
        print(cls.cname)
        print('class methods')

    @staticmethod
    def addition(x,y):#static method
        print(x+y)
        print("static method also called as utility methods")

s=student()
s.display()
s.getcname()
s.addition(30,20)