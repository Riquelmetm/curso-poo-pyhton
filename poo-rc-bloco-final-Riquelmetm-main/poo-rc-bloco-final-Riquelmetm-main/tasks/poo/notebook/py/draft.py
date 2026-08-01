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

notebook = Notebook() # criando notebook
print (notebook)   # msg: Status: Desligado
notebook.usar(10)     # msg: erro: ligue o notebook primeiro
notebook.ligar()      # msg: notebook ligado
print (notebook)    # msg: Status: Ligado
notebook.usar(10)     # msg: Usando por 10 minutos
notebook.desligar()

notebook = Notebook() # criando notebook
print(notebook)    # msg: Status: Desligado, Bateria: Nenhuma
notebook.usar(10)     # msg: erro: ligue o notebook primeiro
notebook.ligar()      # msg: não foi possível ligar
print(notebook)    # msg: Status: Desligado, Bateria: Nenhuma
bateria = Bateria(50) # criando bateria que suporta 50 minutos e começa carregada
print(notebook)    # (50/50)
print(notebook.bateria) # coloca a bateria no notebook
print(notebook)   # msg: Status: Desligado, Bateria: (50/50)
notebook.usar(10)     # msg: notebook desligado
notebook.ligar()      # msg: notebook ligado
print(notebook)   # msg: Status: Ligado, Bateria: (50/50)
notebook.usar(30)     # msb: Usando por 30 minutos
print(notebook)    # msg: Status: Ligado, Bateria: (20/50)
notebook.usar(30)     # msb: Usando por 20 minutos, notebook descarregou
print(notebook)    # msg: Status: Desligado, Bateria: (0/50)
notebook.ligar()      # msg: não foi possível ligar
notebook.removebatt() # msg: bateria removida
print(bateria)    # (0/50)

