class Slot:
    def __init__(self):
        self.__nome = "empty"
        self.__preco:float = 0.00
        self.__quantidade:int = 0
    
    def getnome(self):
        return self.__nome
    
    def getpreco(self):
        return self.__preco
    
    def getquantidade(self):
        return self.__quantidade
    
    def setnome(self, nome:str):
        self.__nome = nome
    
    def setpreco(self, preco:float):
        self.__preco = preco
    
    def setquantidade(self, quantidade:int):
        self.__quantidade = quantidade
    
    def __str__(self):
        return f"{self.__nome:>8} : {self.__quantidade} U : {self.__preco:.2f} RS"

class Maquina:
    def __init__(self, capaci:int):
        self.slots: list[Slot] = [Slot() for i in range(capaci)]
        self.profit = 0
        self.cash:float = 0
        self.capacity = capaci
    
    def adicionarslot(self, slot:Slot):
        self.slots.append(slot)

    
    def __str__(self):
        sla = [f"{i} [{s}]" for i, s in enumerate(self.slots)]   
        slots_formatados = "\n".join(sla)
        return f"saldo: {self.cash:.2f}\n{slots_formatados}"
    
    def set(self, ind:int, nome:str, preco:float, quantidade:int):
        if ind > self.capacity:
            print("fail: indice nao existe")
            return
        slot = self.slots[ind]
        slot.setnome(nome)
        slot.setpreco(preco)
        slot.setquantidade(quantidade)
        return

    def limpar(self, ind:int):
        slot = self.slots[ind]
        slot.setnome("empty")
        slot.setpreco(0.00)
        slot.setquantidade(0)
        return

    def dinheiro(self, b:int):
        self.cash += b
        return

    def troco(self):
        self.profit = self.cash
        self.cash = 0
        print(f"voce recebeu {self.profit:.2f} RS")
        return
    
    def comprar(self, ind:int):

        if ind > self.capacity:
            print("fail: indice nao existe")
            return
        
        slot = self.slots[ind]
        if self.cash < slot.getpreco():
            print("fail: saldo insuficiente")
            return
        if slot.getquantidade() == 0:
            print("fail: espiral sem produtos")
            return

        
        quant = slot.getquantidade() - 1
        slot.setquantidade(quant)
        self.cash -= slot.getpreco()
        print(f"voce comprou um {slot.getnome()}")
        return


    
slot = Slot()
maquina = Maquina(1)

while True:
    a = input()
    print("$" + a)
    b = a.split(" ")
    
    if b[0] == "end":
        break
    
    elif b[0] == "show":
        print(maquina)
    
    elif b[0] == "init":
        maquina = Maquina(int(b[1]))
    
    elif b[0] == "set":
        ind = int(b[1])
        nome = b[2]
        preco = float(b[4])
        quantidade = int(b[3])
        maquina.set(ind, nome, preco, quantidade)
    
    elif b[0] == "limpar":
        maquina.limpar(int(b[1]))

    elif b[0] == "dinheiro":
        maquina.dinheiro(int(b[1]))
    
    elif b[0] == "troco":
        maquina.troco()

    elif b[0] == "comprar":
        maquina.comprar(int(b[1]))


    

        

        
    


