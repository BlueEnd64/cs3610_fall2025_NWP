from abc import ABC, abstractmethod
from SubSystems import EventCatalogSubSystem,TicketInventorySubSystem,PaymentSystemSubSystem,TicketValidationSubSystem,NotificationSystemSubSystem
from Facades import TicketPurchaseFacade,EventCheckInFacade

"""
The file for all the factort methods 
"""


# FACTORY METHOD
class ApplicationModeFactory(ABC):
    @abstractmethod
    def create_facade(self):
        pass

class TicketPurchaseFactory(ApplicationModeFactory):#an concrete factory that creates TicketPurchaseFacade
    
    def create_facade(self):
        eventCatalog = EventCatalogSubSystem()
        inventory = TicketInventorySubSystem()
        paymentSystem = PaymentSystemSubSystem()

        return TicketPurchaseFacade(
            eventCatalog, inventory, paymentSystem
        )
        

class EventCheckInFactory(ApplicationModeFactory):#an concrete factory that creates EventCheckInFacade
    
    def create_facade(self):
            inventory = TicketInventorySubSystem()
            validation = TicketValidationSubSystem()
            notification = NotificationSystemSubSystem()
    
            return EventCheckInFacade(
                inventory, validation, notification
            )
    