class Fone:
    def __init__(self, id:str, numbe:str):
        self.__id = id
        self.__number = numbe

    def getiid(self):
        return self.__id
    

    def getnumber(self):
        return self.__number

    def validar(self):
        validos = "0123456789()-."
        for c in self.getnumber():
            if c not in validos:
                return False
        return True

    
    def __str__(self):
        return f"{self.getiid()}:{self.getnumber()}"


    
class Contato:
    def __init__(self, name:str):
        self.favorito: bool = False
        self.fones: list[Fone] = []
        self.name = name
    
    def __str__(self):
        prefix = "@" if self.favorito else "-"
        tel = [str(f) for f in self.fones]

        return f"{prefix} {self.name} [{', '.join(tel)}]"

    def adicionar(self, nom:str, num:str):
        self.fones.append(Fone(nom, num))
        if self.fones[-1].validar():
            return
        else:
            print("fail: invalid number")
            self.fones.pop(-1)
            return
        
    def remover(self, indice):
        self.fones.pop(indice)
    
    def fav(self):
        self.favorito = not self.favorito

    


contato = Contato("")
fone = Fone("", "")
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break

    elif b[0] == "show":
        print(contato)
    
    elif b[0] == "init":
        contato = Contato(b[1])
    
    elif b[0] == "add":
        contato.adicionar(b[1], b[2])

    elif b[0] == "rm":
        contato.remover(int(b[1]))
    elif b[0] == "tfav":
        contato.fav()
    
