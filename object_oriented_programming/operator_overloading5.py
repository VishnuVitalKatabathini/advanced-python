class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def __mul__(self,other):
        return self.salary*other.days

class TimeSheet:
    def __init__(self,name,days):
        self.name=name
        self.days=days
    def __mul__(self, other):
        return self.days*other.salary

e=Employee('vishnu',1000)
t=TimeSheet('vishnu',30)
print('monthly salary',e*t)
print('monthly salary',t*e)