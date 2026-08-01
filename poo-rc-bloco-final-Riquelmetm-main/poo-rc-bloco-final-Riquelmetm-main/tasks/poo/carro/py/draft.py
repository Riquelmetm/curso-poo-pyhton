class Carro:
    def __init__(self):
        self.passageiro = 0
        self.passageiromax = 2
        self.gas = 0
        self.gasmax = 100
        self.km = 0
    
    def __str__(self) -> str:
        return f"pass: {self.passageiro}, gas: {self.gas}, km: {self.km}"


    def entrar(self):
        if self.passageiro >= self.passageiromax:
            print("fail: limite de pessoas atingido")
            return
        self.passageiro += 1
        return


    def sair(self):
        if self.passageiro <= 0:
            print("fail: nao ha ninguem no carro")
            return
        
        self.passageiro -= 1
        return


    def gasolina(self, gasosa:int):
        self.gas += gasosa
        if self.gas > self.gasmax:
            self.gas = self.gasmax
            return
    
    def dirigir (self, viajar:int):
        if self.gas <= 0:
            print("fail: tanque vazio")
            return
        elif self.passageiro <= 0:
            print("fail: nao ha ninguem no carro")
            return
        
        elif viajar > self.gas:
            self.km += self.gas
            print(f"fail: tanque vazio apos andar {self.gas} km")
            self.gas = 0
            return
        
        self.km += viajar
        self.gas -= viajar


def main():
    carro = Carro()
    while True:
        z = input()
        print("$" + z)
        a = z.split(" ")

        if a[0] == "end":
            break

        elif a[0] == "enter":
            carro.entrar()
        elif a[0] == "leave":
            carro.sair()
        elif a[0] == "show":
            print(carro)
        elif a[0] == "drive":
            viajar = int(a[1])
            carro.dirigir(viajar)
        elif a[0] == "fuel":
            gasosa = int(a[1])
            carro.gasolina(gasosa)

main()