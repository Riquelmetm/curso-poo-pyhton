from abc import ABC, abstractmethod

class valuable(ABC):
    @abstractmethod
    def getLabel(self):
        pass

    @abstractmethod
    def getValue(self):
        pass

    @abstractmethod
    def getVolume(self):
        pass

    


class Coin(valuable):
    def __init__(self, label:str, value:float, volume:int):
        self.label = label
        self.value = value
        self.volume = volume
    
       
    def getLabel(self):
        return self.label

 
    def getValue(self):
        return self.value


    def getVolume(self):
        return self.volume

    


class Item(valuable):
    def __init__(self, label:str, value:float, volume:int):
        super().__init__(label, value, volume)
    
    def getLabel(self):
        return super().getLabel()

    def getValue(self):
        return super().getValue()

    def getVolume(self):
        return super().getVolume()

    
    def __str__(self):
        return f"{self.label}:{self.value:.2f}:{self.volume}"


class Pig:
    def __init__(self):
        