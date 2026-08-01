class Pessoa:
    def __init__(self,nome:str, idade:int):
        self.__idade = idade
        self.__nome = nome
    
    def getidade(self):
        return self.__idade

    def getnome(self):
        return self.__nome

    def __str__(self) -> str:
        return f"{self.getnome()}:{self.getidade()}"

class Moto:
    def __init__(self, power:int):
        self.__pessoa: Pessoa | None = None
        self.__potencia = power
        self.__tempo = 0
    
    def getpessoa(self):
        if self.__pessoa == None:
            return f"empty"
        else:
            return self.__pessoa
    
    def getpotencia(self):
        return self.__potencia
    
    def gettempo(self):
        return self.__tempo

    def __str__(self) -> str:
        return f"power:{self.getpotencia()}, time:{self.gettempo()}, person:({self.getpessoa()})"

    def inserir(self, pessoa:Pessoa | None) -> bool:
        if self.__pessoa is not None:
            print("fail: busy motorcycle")
            return False
        else:
            self.__pessoa = pessoa
            return True
        
    def remover(self):
        if self.__pessoa is None:
            print("fail: empty motorcycle")
            return 
        else:
            print(self.__pessoa)
            self.__pessoa = None
            return
        
    def comprartempo(self, tempo:int):
        self.__tempo += tempo

    def dirigir(self, dirigir:int):
        if self.__tempo == 0:
            print("fail: buy time first")
            return
        if self.__pessoa == None:
            print("fail: empty motorcycle")
            return
        if self.__pessoa.getidade() >10:
            print("fail: too old to drive")
            return
        self.__tempo -= dirigir
        if self.__tempo <= 0:
            x = abs(self.__tempo)
            print(f"fail: time finished after {x} minutes")
            self.__tempo = 0
            return
        
    def buzinar(self):
        f = "e"
        print(f"P{f *self.__potencia}m")
        return 
    

moto = Moto(1)

while True:
    a = input()
    print("$" + a)
    b = a.split(" ")
    c = b[0]

    if  c == "end":
        break

    elif c == "show":
        print(moto)
    
    elif c == "drive":
        dirigir = int(b[1])
        moto.dirigir(dirigir)
    
    elif c == "remover":
        moto.remover()
    
    elif c == "init":
        power = int(b[1])
        moto = Moto(power)
    
    elif c == "leave":
        moto.remover()

    elif c == "buy":
        tempo = int(b[1])
        moto.comprartempo(tempo)
    
    elif c == "enter":
        nome = b[1]
        idade = int(b[2])
        pessoa = Pessoa(nome, idade)
        moto.inserir(pessoa)
    
    elif c == "honk":
        moto.buzinar()