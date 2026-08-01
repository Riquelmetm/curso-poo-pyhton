class Animal:
    def __init__(self, especie:str, som:str):
        self.especie = especie
        self.vida = 0
        self.som = som
    
    
    def __str__(self) -> str:
        return f"{self.especie}:{self.vida}:{self.som}"
    
    def makesound(self) -> str:
        if self.vida == 0:
            return "---"
        elif self.vida >= 4:
            return "RIP"
        return f"{self.som}"
    
    def ageby(self, num:int):
        self.vida+= num
        if self.vida >= 4:
            self.vida = 4
            print(f"warning: {self.especie} morreu")
        
def main():
    while True:
        sla = input()
        print ("$" + sla)
        a: list[str] = sla.split(" ")
        if a[0] == "init":
            especie = a[1]
            som = a[2]
            
            animal = Animal(especie, som)
        elif a[0] == "end":
            break
        elif a[0] == "grow":
            num = int(a[1])
            animal.ageby(num)    
        elif a[0] == "noise": 
            print(animal.makesound())
        elif a[0] == "show":
            print(animal)

main()