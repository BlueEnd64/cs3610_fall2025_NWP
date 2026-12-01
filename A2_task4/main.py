from Factories import TicketPurchaseFactory,EventCheckInFactory

class Client():
    @staticmethod
    def __init__():
        print("1. Purchase Event ticket")
        print("2. Check In to Event")
        print("0. Exit\n")
        y=True
        while(y==True):   
            try: 
                ask=int(input("Select an opration: "))
                print(ask)
                if(ask==1):
                    print("Purchase Event ticket")
                    TicketPurchaseFactory().create_facade().purchase_ticket()
                    y=False
                elif(ask==2):
                    print("Check In to Event")
                    y=False
                    EventCheckInFactory().create_facade().check_in()
                elif(ask==0):
                    print("Exit")
                    y=False
                    exit
                else:
                    raise
            except:
                print("Error")


Client()





