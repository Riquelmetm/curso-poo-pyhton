class Camisa:
    def __init__(self):
        self.__tamanho = ""
    
    def settamanho(self, valor:str):
        if valor == "PP" or valor == "P" or valor == "M" or valor == "G" or valor == "GG" or valor == "XG":
            self.__tamanho = valor
            return
        else:
            print("fail: Valor inválido, tente PP, P, M, G, GG ou XG")
        return
    
    def gettamanho(self):
        return self.__tamanho
    
    def __str__(self) -> str:
        return f"size: ({self.gettamanho()})"
    
roupa = Camisa()
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break

    elif b[0] == "size":
        valor = b[1]
        roupa.settamanho(valor)
    
    elif b[0] == "show":
        print(roupa)