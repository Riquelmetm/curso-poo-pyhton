from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def apresentar(self):
        pass
    
    @abstractmethod
    def som(self):
        pass
    
    @abstractmethod
    def mover(self):
        pass


class Leao(Animal):
    def __init__(self, name):
        super().__init__(name)

    def apresentar(self):
        print(f"Eu sou um {self.name}")
    

    def som(self):
        print("Roarrrr")
    
    def mover(self):
        print("andar")

class Elefante(Animal):
    def __init__(self, name):
        super().__init__(name)
    
    def apresentar(self):
        print(f"Eu sou um {self.name}")
    

    def som(self):
        print("truufh")
    
    def mover(self):
        print("andar lento")

class Cobra(Animal):
    def __init__(self, name):
        super().__init__(name)

    def apresentar(self):
        print(f"Eu sou um {self.name}")
    

    def som(self):
        print("sxsxsx")
    
    def mover(self):
        print("rastejar")


leao = Leao("leao")
leao.apresentar()
leao.som()
leao.mover()

elefante = Elefante("elefante")
elefante.apresentar()
elefante.som()
elefante.mover()

cobra = Cobra("cobra")
cobra.apresentar()
cobra.som()
cobra.mover()