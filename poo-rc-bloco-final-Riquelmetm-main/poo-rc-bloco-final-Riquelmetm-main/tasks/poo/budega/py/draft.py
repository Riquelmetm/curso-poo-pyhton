class Pessoa:
    def __init__(self, nome:str):
        self.nome = nome
    
    def __str__(self) -> str:
        return f"{self.nome}"
    

class Budega:
    def __init__(self, qtdcaixa:int) -> None:
        self.caixa: list [Pessoa | None] = [None] * qtdcaixa
        self.fila: list[Pessoa | None] = []
    
    def __str__(self) -> str:
        caixas = ['-----' if p is None else p.nome for p in self.caixa]
        fila = ['' if p is None else p.nome for p in self.fila]
        return f"Caixas: [{', '.join(caixas)}]\nEspera: [{', '.join(fila)}]"

        
    def arrive(self, pess: Pessoa | None) -> None:
        self.fila.append(pess)
        return

    def call(self, call:int):
        if not self.fila:
            print("fail: sem clientes")
            return

        elif self.caixa[call] is None:
            self.caixa[call] = self.fila[0]
            self.fila.pop(0)
            return
        else:
            print("fail: caixa ocupado")
            return
        
    def finish(self, index:int):
        caixa = len(self.caixa) - 1
        if index > caixa:
            print("fail: caixa inexistente")
            return
        if self.caixa[index] is None:
            print("fail: caixa vazio")
        else:
            for i in range(len(self.caixa)):
                if i == index:
                    cliente = self.caixa[i]
                    self.caixa[i] = None
                    return cliente

caixa = Budega(1)
pessoa = None
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break
    elif b[0] == "init":
        caixa = Budega(int(b[1]))

    elif b[0] == "show":
        print(caixa)
    
    elif b[0] == "arrive":
        pessoa = Pessoa(b[1])
        caixa.arrive(pessoa)
    
    elif b[0]  == "call":
        caixa.call(int(b[1]))

    elif b[0] == "finish":
        caixa.finish(int(b[1]))