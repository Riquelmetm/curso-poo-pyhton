from abc import ABC, abstractmethod

#classeh
class Veiculo(ABC):
    def __init__(self, id:str, tipo:str):
        self.id = id
        self.tipo = tipo
        self.horaentrada = 0

    def __str__(self):
        return f"{self.tipo:_>10} : {self.id:_>10} : {self.horaentrada}"

    @abstractmethod
    def calcularvalor(self, saida:int):
        pass


    

class Bike(Veiculo):
    def __init__(self, id: str):
        super().__init__(id, "Bike")

    def calcularvalor(self,saida:int):
        return 3


class Moto(Veiculo):
    def __init__(self, id: str):
        super().__init__(id, "Moto")
    
    def calcularvalor(self, saida:int) -> float:
        calculo = saida - self.horaentrada
        calculo = calculo/20
        return calculo


class Carro(Veiculo):
    def __init__(self, id: str):
        super().__init__(id, "Carro")
       

    def calcularvalor(self, saida:int) -> float:
        calculo = saida - self.horaentrada
        calculo = calculo/10
        if calculo <= 5:
            calculo = 5
        return calculo
        


class Estacionamento():
    def __init__(self):
        self.veiculos: list[Veiculo] = []
        self.horaatual = 0

    def estacionar(self, veiculo: Veiculo):
        veiculo.horaentrada = self.horaatual
        self.veiculos.append(veiculo)
        return
    
    def passartempo(self, hora:int):
        self.horaatual += hora
        return

    def __str__(self) -> str:
        lista = "\n".join([str(i) for i in self.veiculos])
        if not self.veiculos:
            return f"Hora atual: {self.horaatual}"

        return f"{lista}\nHora atual: {self.horaatual}"

    def pagar(self, nome:str):
        encontrado = ""
        for i in self.veiculos:
            if i.id == nome:
                encontrado = i
        if encontrado:
            valor = encontrado.calcularvalor(self.horaatual)
            print(f"{encontrado.tipo} chegou {encontrado.horaentrada} saiu {self.horaatual}. Pagar R$ {valor:.2f}")
            self.veiculos.remove(encontrado)
            return
        return
        



estacionamento = Estacionamento()

while True:
    a = input()

    print("$" + a)
    b = a.split(" ")

    if b[0] == "show":
        print(estacionamento)
    
    elif b[0] == "tempo":
        estacionamento.passartempo(int(b[1]))

    
    elif b[0] == "estacionar":
        if b[1] == "bike":
            veiculo = Bike(b[2])
            estacionamento.estacionar(veiculo)
        
        if b[1] == "moto":
            veiculo = Moto(b[2])
            estacionamento.estacionar(veiculo)
        
        if b[1] == "carro":
            veiculo = Carro(b[2])
            estacionamento.estacionar(veiculo)
    elif b[0] == "end":
        break

    elif b[0] == "pagar":
        estacionamento.pagar(b[1])
    

