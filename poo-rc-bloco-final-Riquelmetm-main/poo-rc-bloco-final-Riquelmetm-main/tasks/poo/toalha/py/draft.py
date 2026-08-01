
class Towel:
    def __init__(self, color: str, size: str):
        self.color: str = color
        self.size: str = size
        self.wetness: int = 0
    
    def getMaxWetness(self) -> int:
        if self.size == "P":
            return 10
        if self.size == "M":
            return 20
        if self.size == "G":
            return 30
        return 0

    def dry(self, amount: int) -> None:
        self.wetness += amount
        if self.wetness > self.getMaxWetness():
            print("toalha encharcada")
            self.wetness = self.getMaxWetness()
    
    def wringOut(self) -> None:
        self.wetness = 0
    
    def isDry(self) -> bool:
        return self.wetness == 0


    def show(self) -> None:
        print(self)

    def __str__(self) -> str:
        return f"{self.color} {self.size} {self.wetness}"

# Testes
toalha = Towel("Verde", "G")
toalha.dry(2)
print(toalha)
toalha.dry(28)
print(toalha)
toalha.dry(60)
print(toalha)
toalha.show()
toalha.isDry()
print(toalha)
toalha.wringOut()
print(toalha)

toalha = Towel("Rosa", "P")
print(toalha)