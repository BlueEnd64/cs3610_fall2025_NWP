from CalgaryZooClass import CalgaryZoo
from TorontoZooClass import TorontoZoo
from IZooClass import IZoo

class client():
    def __init__(self):
        self.__available_zoos = [TorontoZoo,CalgaryZoo]
        self.__selected_zoo="test"
        self.__outputFormat="test"
    
    def addZoo(zoo : IZoo) -> None:
        pass
    
    def removeZoo(zooName):
        pass
    
    def selectZoo(self, zooName):
        if zooName.lower()=='toronto':
            return TorontoZoo()
        elif zooName.lower()=='calgary':
            return CalgaryZoo()
    
    
"""
Toronto=TorontoZoo()
    
Toronto.startVisit()
Calgary=CalgaryZoo()
    
Calgary.startVisit()
"""