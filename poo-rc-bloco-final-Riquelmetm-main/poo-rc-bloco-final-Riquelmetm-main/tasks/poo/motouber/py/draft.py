class Pessoa:
    def __init__(self, nome:str, din:int):
        self.nome = nome
        self.dinheiro = din
    
    def gastar(self, din:int):
        self.dinheiro -= din

    def __str__(self) -> str:
        return f"{self.nome}:{self.dinheiro}"


class Moto:
    def __init__(self):
        self.custo = 0
        self.motorista: Pessoa | None = None
        self.passageiro: Pessoa | None = None
    
    def subirmoto(self, nome:str, cost:int):
        driver = Pessoa(nome, cost)
        self.motorista = driver
    
    def subirmotopa (self, nome:str, cost:int):
        pess = Pessoa(nome, cost)
        self.passageiro = pess

    def dirigir(self, din:int):
        self.custo += din
        return

    def descerpass (self):
        self.passageiro.dinheiro -= self.custo
        if self.passageiro.dinheiro < self.custo:
            print("fail: Passenger does not have enough money")
            self.passageiro.dinheiro = 0
            print(f"{self.passageiro} left")
            self.motorista.dinheiro += self.custo
            self.custo = 0
            self.passageiro = None
            return


        else:
            self.motorista.dinheiro += self.custo
            self.custo = 0
            print(f"{self.passageiro} left")
            self.passageiro = None
            return


    def __str__(self) -> str:
        return f"Cost: {self.custo}, Driver: {self.motorista}, Passenger: {self.passageiro}"
    


driver = Pessoa("", 0)
pess = Pessoa("", 0)
moto = Moto() 
while True:
    a = input()
    print ("$" + a)
    b = a.split(" ")

    if b[0] == "show":
        print(moto)
    
    elif b[0] == "end":
        break

    elif b[0] == "setDriver":
        nome = b[1]
        cost = int(b[2])
        moto.subirmoto(nome, cost)

    elif b[0] == "setPass":
        nome = b[1]
        cost = int(b[2])
        moto.subirmotopa(nome, cost)
    
    elif b[0] == "drive":
        din = int(b[1])
        moto.dirigir(din)

    elif b[0] == "leavePass":
        moto.descerpass()

    