class Employee:
    '''this is the doc string we can place the description of the class'''
    print(__doc__)
    def __init__(self,eno,ename,esal,eaddr):
        self.eaddr = eaddr
        self.eno=eno
        self.esal=esal
        self.ename = ename

        print(type(self))

    def info(self):
        print('*'*30)
        print('employee name is {}'.format(self.ename))
        print('employe id is {}'.format(self.eno))
        print('employe sal is {}'.format(self.esal))
        print('employe address is {}'.format(self.eaddr))
        print("*"*30)
e1=Employee(100,'ramu',20000,'hyderabad')
e2=Employee(200,'vishnu',25000,'hyderabad')
e1.info()
e2.info()
print(help(Employee))
print(Employee.__doc__)#this will print the doc string in the Employee class i.e. accessing the dco string in the Employee class

