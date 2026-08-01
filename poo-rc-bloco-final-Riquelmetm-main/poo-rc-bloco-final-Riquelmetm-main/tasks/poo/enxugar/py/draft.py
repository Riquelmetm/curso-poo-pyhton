class Toalha:
    def __init__(self, cor:str, tamanho:str):
        self.cor = cor
        self.tamanho = tamanho
        self.molhado = 0
    
    def maximomolhado(self):
        if self.tamanho == "P":
            return 10
        elif self.tamanho == "M":
            return 20
        elif self.tamanho == "G":
            return 30
        return 0

    def molhar(self, molhar:int):
        self.molhado += molhar
        if self.molhado >= self.maximomolhado():
            self.molhado = self.maximomolhado()
            print("toalha encharcada")
            return
        return
    
    def enxugar(self):
        self.molhado = 0
        return
    
    def torcer(self) -> bool:
        if self.molhado == 0:
            print("sim")
            return True
        else:
            print("nao")
            return False

    def __str__(self) -> str:
        return f"Cor: {self.cor}, Tamanho: {self.tamanho}, Umidade: {self.molhado}"



def main():
    towel = None
    while True:

        z = input().strip()
        print("$" + z)
        a: list[str] = z.split(" ")

        if a[0] ==  "criar":
            cor: str = a[1]
            tam: str = a[2]
            towel = Toalha(cor, tam)
    
        elif a[0] == "mostrar":
                print(towel)

        elif a[0] == "seca":
            towel.torcer()

        elif a[0] == "enxugar":
            molhar = int(a[1])
            towel.molhar(molhar)

        elif a[0] == "torcer":
            towel.enxugar()

        elif a[0] == "end":
            break
main()