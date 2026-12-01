from abc import ABC, abstractmethod

#class EmployeeType(): # an abstract class representing an abstraction for the employee type
    #pass

class PaymentProcessor(): # the Implementation Interface
    pass

class Payment(): # an concrete classes for specific implementations of the 3 Payment Methods
    
    def bankTransfer():
        pass
    
    def cheque():
        pass
    
    def digitalWallet():
        pass
    
    

# BRIDGE PATTERN: Implementation
class DeliveryMethod(ABC):

    @abstractmethod
    def deliver(self, filename, content):
        pass


class BankTransferMethod(DeliveryMethod):

    def deliver(self, filename, content):
        print(f"{filename} Paid based on: {content}")
        print(f"Sending by Bank Transfer")
        

class ChequeMethod(DeliveryMethod):

    def deliver(self, filename, content):
        print(f"{filename} Paid based on: {content}")
        print(f"Sending to Cheque")
        
class DigitalWalletMethod(DeliveryMethod):

    def deliver(self, filename, content):
        print(f"{filename} Paid based on: {content}")
        print(f"Sending to Digital Wallet")



# FACTORY METHOD PATTERN: Creator
class DeliveryFactory(ABC):

    @abstractmethod
    def create_delivery(self):
        pass


class BankTransferFactory(DeliveryFactory):

    def create_delivery(self):
        return BankTransferMethod()


class ChequeFactory(DeliveryFactory):

    def create_delivery(self):
        return ChequeMethod()
    
class DigitalWalletFactory(DeliveryFactory):

    def create_delivery(self):
        return DigitalWalletMethod()

# BRIDGE PATTERN: Abstraction
class EmployeeTypes(ABC):

    def __init__(self, delivery):
        self.delivery = delivery

    @abstractmethod
    def generate(self):
        pass

    def deliver(self):
        filename, content = self.generate()
        self.delivery.deliver(filename, content)
        
# Refined Abstractions
class Hourly(EmployeeTypes):

    def generate(self):
        print("\nGenerating salary Report...")
        return "Hourly employees", "hours worked"


class Salaried(EmployeeTypes):

    def generate(self):
        print("\nGenerating salary Report...")
        return "Salaried employees", "a fixed monthly amount"
    
class Contractors(EmployeeTypes):

    def generate(self):
        print("\nGenerating salary Report...")
        return "Contractors", "project deliverables"
    
# CLIENT

# Factories create delivery implementations
BankTransfer_factory = BankTransferFactory()
Cheque_factory = ChequeFactory()
DigitalWallet_factory = DigitalWalletFactory()

BankTransfer = BankTransfer_factory.create_delivery()
Cheque = Cheque_factory.create_delivery()
DigitalWallet = DigitalWallet_factory.create_delivery()

# Employees can use different delivery methods
reports = [
    Hourly(BankTransfer),
    Hourly(Cheque),
    Hourly(DigitalWallet),
    
    Salaried(BankTransfer),
    Salaried(Cheque),
    Salaried(DigitalWallet),
    
    Contractors(BankTransfer),
    Contractors(Cheque),
    Contractors(DigitalWallet)
    
]

# Generate and deliver reports
for report in reports:
    report.deliver()