from abc import ABC, abstractmethod


"""
we must put the product classes at the top for this example
as the class for the Concrete Creators need the product class
defined before hand 

this does not mean this is done all the time
"""

class Product(ABC):
    
    @abstractmethod
    def operation(self):
        pass
    
class ConcreteProduct1(Product):
    
    def operation(self):
        return "I am Product1"
    
class ConcreteProduct2(Product):
    
    def operation(self):
        return "I am Product2"
    

class Creator(ABC):
    
    def __init__(self):
        self.product=self.factoryMethod() #Note product will be a class
    
    @abstractmethod
    def factoryMethod(self):
        pass
    
    def someOperation(self):
        print(self.product.operation())# because product is a class what 
        # will be outputted will be the return from the operation method of the class
        # which product is.
        


class ConcreteCreator1(Creator):
    
    def factoryMethod(self)->ConcreteProduct1:
        return ConcreteProduct1()
    
class ConcreteCreator2(Creator):
    
    def factoryMethod(self)->ConcreteProduct2:
        return ConcreteProduct2()
    

def client():
    client1 = ConcreteCreator1()
    client1.someOperation()

client()