class Grafite:
    def __init__(self, thick:float, hard:str, size:int):
        self.__thickness: float = thick
        self.__hardness:str = hard
        self.__size:int = size

    def getsize(self):
        return self.__size
    def gethard(self):
        return self.__hardness
    def getthick(self):
        return self.__thickness
    
    def setsize(self, valor:int):
        self.__size = valor
        return
    
    def usagepersheet(self):
        if self.__hardness == "HB":
            return 1
        elif self.__hardness == "2B":
            return 2
        elif self.__hardness == "4B":
            return 4
        elif self.__hardness == "6B":
            return 6
    
    def __str__(self) -> str:
        return f"[{self.getthick()}:{self.gethard()}:{self.getsize()}]"
    

class Pencil:
    def __init__(self, thick:float) -> None:
        self.thickness = thick
        self.tip: Grafite | None = None
        self.barrel: list[Grafite | None] = []
    
    def insert(self, lead: Grafite):
        if lead.getthick() != self.thickness:
            print("fail: calibre incompatível")
            return
        
        elif self.tip is not None:
            print("fail: ja existe grafite")
            return
        self.barrel.append(lead) 
    
    def remover(self):
        if self.tip is None:
            print("fail: nao existe grafite")
        self.tip = None
        return
    
    def writepage(self):

        if self.tip is None:
            print("fail: nao existe grafite no bico")
            return
        
        if self.tip.getsize() <= 10:
            print("fail: tamanho insuficiente")
            return
        
        gasto = self.tip.usagepersheet()

        tamanho = self.tip.getsize() - gasto

        if tamanho >= 10:
            self.tip.setsize(tamanho)
            return
        
        else:
            self.tip.setsize(10)
            print("fail: folha incompleta")
        
    def pull(self):
        if self.tip is not None:
            print("fail: ja existe grafite no bico")
            return
        self.tip = self.barrel[0]
        self.barrel.pop(0)
        return

    def __str__(self) -> str:
        bico = "[]"
        if self.tip is not None:
            bico = str(self.tip)
        tambor_str = "".join([str(g) for g in self.barrel])
        return f"calibre: {self.thickness}, bico: {bico}, tambor: <{tambor_str}>"



grafite = Grafite(1, "a", 4)
lapiseira = Pencil(0)
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0]== "end":
        break

    elif b[0] == "show":
        print(lapiseira)
    
    elif b[0] == "init":
        thick = float(b[1])
        lapiseira = Pencil(thick)

    elif b[0] == "insert":
        thick = float(b[1])
        hard = b[2]
        size = int(b[3])
        lead = Grafite(thick, hard, size)
        lapiseira.insert(lead)

    elif b[0] == "remove":
        lapiseira.remover()
    
    elif b[0] == "write":
        lapiseira.writepage()

    elif b[0] == "pull":
        lapiseira.pull()
        