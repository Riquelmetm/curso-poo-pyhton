class Pessoa:
    def __init__(self, name:str, age:int):
        self.name = name
        self.age = age

    def __str__ (self):
        return f"name:{self.name}, age:{self.age}"

class Pula:
    def __init__(self):
        self.playing: list[Pessoa | None] = []
        self.waiting: list[Pessoa | None] = []
    
    def adicionar(self, p:Pessoa|None):
        self.waiting.append(p)
    
    def adicionarpula(self):
        self.playing.append(self.waiting.pop(0))
    
    def sair(self):
        if not self.playing:
            return
        self.waiting.append(self.playing[0])
        self.playing.pop(0)
        return
    
    def remover(self,x:str):
        for i in self.waiting:
            if i.name == x:
                self.waiting.remove(i)
                return
        for k in self.playing:
            if k.name == x:
                self.playing.remove(k)
                return
        print(f"fail: {x} nao esta no pula-pula")
        return

    def __str__(self):
        nomefila = ["" if p is None else f"{p.name}:{p.age}" for p in self.waiting]
        nomeplaying = ["" if p is None else f"{p.name}:{p.age}" for p in self.playing]
        inverterfila = nomefila[::-1]
        inverterplaying = nomeplaying[::-1]
        return f"[{', '.join(inverterfila)}] => [{', '.join(inverterplaying)}]"

pula = Pula()
p = Pessoa("",0)
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break

    elif b[0] == "show":
        print(pula)

    elif b[0] == "arrive":
        p = Pessoa(b[1], int(b[2]))
        pula.adicionar(p)
    
    elif b[0] == "enter":
        pula.adicionarpula()

    elif b[0] == "leave":
        pula.sair()
    
    elif b[0] == "remove":
        pula.remover(b[1])
    
