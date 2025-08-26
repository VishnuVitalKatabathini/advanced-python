from abc import *
class Vehicle(ABC):
    @abstractmethod
    def get_no_of_wheels(self):
        pass
    @abstractmethod
    def m2(self):pass # Can't instantiate abstract class Bus without an implementation for abstract method 'm2'
    #since if abstract class contains at-least one abstract method then instantiation is not possible
    #we can only instantiate  if abstract class does not contain
    # 1. abstractmethod or 2.class should not be the abstract class
class Bus(Vehicle):
    def get_no_of_wheels(self):
        return 7
class Auto(Vehicle):
    def get_no_of_wheels(self):
        return 3

b=Bus()
print(b.get_no_of_wheels())
a=Auto()
print(a.get_no_of_wheels())
