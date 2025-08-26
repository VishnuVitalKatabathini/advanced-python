class Car:
    def __init__(self,name,model,color):
        self.name=name
        self.model=model
        self.color=color
    def info(self):
        print('car name',self.name)
        print('model',self.model)
        print('color',self.color)

class Employee:
    def __init__(self,name,eno):
        self.name=name
        self.eno=eno
        self.car=Car(input('enter car name'),input('enter model'),input('enter color'))

    def emp_info(self):
        print('employee name',self.name)
        print('employee id',self.eno)
        print('employee car')
        self.car.info()

e1=Employee(input('enter employee name'),input('enter id'))
e1.emp_info()