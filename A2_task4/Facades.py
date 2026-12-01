from abc import ABC

"""
The file for all the facade methods 
"""

class TicketPurchaseFacade(ABC):
    
    def __init__(self,eventCatalog,inventory,paymentSystem):
        self.eventCatalog=eventCatalog
        self.inventory=inventory
        self.paymentSystem=paymentSystem
    
    def purchase_ticket(self):
        print("\n--- Ticket Purchase ---\n")
        print(self.eventCatalog.method())
        print(self.inventory.CheckMethod())
        print(self.inventory.ReserveMethod())
        print(self.paymentSystem.method())
        print("Ticket Purchase: Successful!")
    
    
    
class EventCheckInFacade(ABC):
    
    def __init__(self,inventory,validation,notification):
        self.inventory=inventory
        self.validation=validation
        self.notification=notification
    
    def check_in(self):
        
        print("\n--- Event Check-in ---\n")
        print(self.inventory.RetrievingMethod())
        print(self.validation.method())
        print(self.notification.method())
        print("Event Check-in: Successful!")
    