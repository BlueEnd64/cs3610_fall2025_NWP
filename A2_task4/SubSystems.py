"""
All the sub-systems used by both EventCheckInFacade and TicketPurchaseFacade
I made one file for them all over a file for each sub-system as not to have 
too many files.
"""


class EventCatalogSubSystem:

    @staticmethod
    def method():
        "A hypothetically complicated method"
        return "EventCatalog: Searching for event..."
    
class TicketInventorySubSystem:

    @staticmethod
    def CheckMethod():
        "A hypothetically complicated method"
        return "TicketInventory: Checking availability..."
    
    @staticmethod
    def ReserveMethod():
        "A hypothetically complicated method"
        return "TicketInventory: Reserving ticket..."
    
    @staticmethod
    def RetrievingMethod():
        "A hypothetically complicated method"
        return "TicketInventory: Retrieving reserved ticket..."
    
class PaymentSystemSubSystem:

    @staticmethod
    def method():
        "A hypothetically complicated method"
        return "PaymentSystem: Processing payment..."
    
class TicketValidationSubSystem:

    @staticmethod
    def method():
        "A hypothetically complicated method"
        return "TicketValidation: Validating ticket..."
    
class NotificationSystemSubSystem:

    @staticmethod
    def method():
        "A hypothetically complicated method"
        return "NotificationSystem: Sending check-in confirmation..."
    