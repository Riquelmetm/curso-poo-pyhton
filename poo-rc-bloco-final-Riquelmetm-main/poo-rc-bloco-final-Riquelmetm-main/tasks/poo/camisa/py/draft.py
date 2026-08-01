class Camisa:
    def __init__(self):
        
        self.__tamanho: str = ""
    
    def getTamanho(self):
        return self.__tamanho
    
    def settamanho(self, tamanho:str):
        self.__tamanho = tamanho

roupa = Camisa()
while roupa.getTamanho() == "":
    print("Digite seu tamanho de roupa")
    tamanho = input()
    if tamanho == "P" or tamanho == "M" or tamanho == "G" or tamanho == "GG" or tamanho == "XG":
        roupa.settamanho(tamanho)
print("Parabens, voce comprou uma roupa tamanho: ", roupa.getTamanho())