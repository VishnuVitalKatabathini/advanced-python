#abstracg method can be implemented by importing the adc module and @abstractmethod decorator
from abc import *
class Vehicle:
    @abstractmethod
    def get_no_of_wheels(self):pass
    #this is the implementation of abstract method