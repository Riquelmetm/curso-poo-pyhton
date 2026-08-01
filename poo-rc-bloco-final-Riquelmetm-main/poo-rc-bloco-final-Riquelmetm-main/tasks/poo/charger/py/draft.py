class Notebook:
    def __init__(self):
        self.ligado: bool = False 
        self.bateria: Bateria | None = None
        self.carregador: Carregador | None = None
        self.uso = 0


    def removebatt(self):
        if self.bateria is None:
            print("fail: Sem bateria")
            return

        print(f"Removido {self.bateria.bateria}/{self.bateria.capacidade}")
        self.bateria = None
        return 

    def removercarr(self):
        if self.carregador is None and self.bateria is None:
            print("fail: Sem carregador")
            self.ligado = False
            return
        if self.carregador is None:
            print("fail: Sem carregador")
            return

        print(f"Removido {self.carregador.potencia}W")
        self.carregador = None
        return
    
    def addbate(self, capa:int):
        if self.bateria is not None:
            return f"fail: ja existe bateria"
        notebook.bateria = Bateria(capa)
        

    def ligar(self):
        if (self.bateria is None or self.bateria.bateria == 0) and self.carregador is None:
            print("fail: não foi possível ligar")
            return
        self.ligado = True
    
    def desligar(self):
        self.ligado = False
        return

    def usar(self, num:int):
        if self.ligado and self.bateria is not None and self.carregador is not None:
            self.uso += num
            self.bateria.bateria += self.carregador.potencia * num
            if self.bateria.bateria >50:
                self.bateria.bateria = 50
                return
            
            if self.bateria.bateria <= 0:
                self.bateria.bateria = 0
                print("fail: descarregou")
                self.ligado = False
                return
            return
        
        if self.ligado and self.bateria is not None:
            self.uso += num
            self.bateria.bateria -= num
            if self.bateria.bateria <= 0:
                self.bateria.bateria = 0
                print("fail: descarregou")
                self.ligado = False
                return
            return

        if self.ligado and self.carregador is not None:
            self.uso += num
            return
        


        else:
            print("fail: desligado")
            return

    def __str__(self) -> str:
        status = "ligado" if self.ligado else "desligado"
        result = f"Notebook: {status}"

        if self.ligado:
            result += f" por {self.uso} min" 

        if self.carregador is not None:
            result += f", Carregador {self.carregador}"

        if self.bateria is not None:
            result += f", Bateria {self.bateria}"

        return result

class Bateria:
    def __init__(self, capacidade:int):
        self.bateria = capacidade
        self.capacidade = capacidade
    
    def __str__(self) -> str:
        return f"{self.bateria}/{self.capacidade}"

class Carregador:
    def __init__(self, potencia:int):
        self.potencia = potencia
    
    def __str__(self) -> str:
        return f"{self.potencia}W"

bateria = Bateria(0)
carregador = Carregador(0)
notebook = Notebook()

while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break
    elif b[0] == "show":
        print(notebook)

    elif b[0] == "turn_on":
        notebook.ligar()
    
    elif b[0] == "use":
        num = int(b[1])
        notebook.usar(num)
    
    elif b[0] == "set_charger":
        if notebook.carregador is not None:
            print("fail: carregador já conectado")
            continue
        notebook.carregador = Carregador(int(b[1]))
    
    elif b[0] == "use":
        notebook.usar(int(b[1]))

    elif b[0] == "turn_off":
        notebook.desligar()

    elif b[0] == "rm_charger":
        notebook.removercarr()

    elif b[0] == "set_battery":
        notebook.addbate(int(b[1]))
    
    elif b[0] == "rm_battery":
        if notebook.bateria is None and notebook.carregador is None:
            notebook.ligado = False
        notebook.removebatt()
