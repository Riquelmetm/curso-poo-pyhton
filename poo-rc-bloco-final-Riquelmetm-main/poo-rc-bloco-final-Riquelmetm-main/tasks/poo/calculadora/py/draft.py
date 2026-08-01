class Calculadora:
    def __init__(self, bate:int):
        self.bateria = 0
        self.bateriamax  = bate
        self.display = 0
    
    def __str__(self) -> str:
        return f"display = {self.display:.2f}, battery = {self.bateria}"
    
    def recarregar(self, cargaa:int):
        self.bateria += cargaa
        if self.bateria >= self.bateriamax:
            self.bateria = self.bateriamax
            return
        return

    def somar(self, c:int, b:int):
        if self.bateria <= 0:
            print("fail: bateria insuficiente")
            return
        else:
            self.display = c + b
            self.bateria -=1
            return


    def dividir(self, num:int, den:int):
        if den == 0:
            print("fail: divisao por zero")
            self.bateria -= 1
            return
        
        elif self.bateria <= 0:
            print("fail: bateria insuficiente")
            return
        else:
            self.bateria = self.bateria - 1
            self.display = num/den
            return
    
    
def main():
    calculadora = Calculadora(0)
    while True:
        z = input()
        print("$" + z)
        a = z.split(" ")

        if a[0] == "init":
            carga  = int(a[1])
            calculadora = Calculadora(carga)
        
        elif a[0] == "show":
            print(calculadora)
        
        elif a[0] == "end":
            break

        elif a[0] == "charge":
            cargaa = int(a[1])
            calculadora.recarregar(cargaa)
        
        elif a[0] == "sum":
            c = int(a[1])
            b = int(a[2])
            calculadora.somar(c, b)
        
        elif a[0] == "div":
            den = int(a[2])
            num = int(a[1])
            calculadora.dividir(num, den)
main()