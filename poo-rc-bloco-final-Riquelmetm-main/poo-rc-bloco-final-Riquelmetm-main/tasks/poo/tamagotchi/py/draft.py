class Tamagochi:
    def __init__(self, energia:int, limpeza:int):
        self.energymax = energia
        self.cleanmax = limpeza
        self.energy = energia
        self.clean = limpeza
        self.age = 0
        self.alive = True

    def __str__(self) -> str:
        return f"E:{self.energy}/{self.energymax}, L:{self.clean}/{self.cleanmax}, I:{self.age}"

class Game:
    def __init__(self, pet: Tamagochi):
        self.pet: Tamagochi = pet
    
    def __str__(self) -> str:
        return f"{self.pet}"

    def play(self):
        if self.pet.alive:
            if self.pet.clean > 0 and self.pet.energy >0:
                self.pet.energy -= 2
                self.pet.clean -= 3
                self.pet.age += 1
            if self.pet.energy <= 0:
                self.pet.alive = False
                print("fail: pet morreu de fraqueza")
                self.pet.energy = 0
                return
            if self.pet.clean <= 0:
                self.pet.clean = 0
                self.pet.alive = False               
                print("fail: pet morreu de sujeira")
                return
        else:
            print("fail: pet esta morto")

        return

    def dormir(self):
        if self.pet.alive:

            if self.pet.energy <= 0:
                print("fail: pet esta morto")
                return
            if self.pet.clean <= 0:
                print("fail: pet morreu de sujeira")
                return
            oi = self.pet.energymax - 5
            if self.pet.energy <= oi:
                self.pet.energy = self.pet.energymax
                self.pet.age += 6
                return
            print("fail: nao esta com sono")
            return
        else:
            print("fail: pet esta morto")
    
    def shower(self):
        if self.pet.alive:

            if self.pet.energy == 0:
                print("fail: pet esta morto")
                return
            if self.pet.clean == 0:
                print("fail: pet morreu de sujeira")
                return
            self.pet.energy -= 3
            self.pet.clean = self.pet.cleanmax
            self.pet.age += 2
            return
        else:
            print("fail: pet esta morto")

tama = Tamagochi(0,0)
game = Game(tama)
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break

    elif b[0] == "init":
        tama =  Tamagochi(int(b[1]), int(b[2]))
        game = Game(tama)
    
    elif b[0] == "show":
        print(game)

    elif b[0] == "play":
        game.play()
    
    elif b[0] == "sleep":
        game.dormir()
    
    elif b[0] == "shower":
        game.shower()