from abc import ABC, abstractmethod

class IAnimal(ABC):
    """Abstract Product Interface"""

    
    def say(self) -> str:
        pass
    