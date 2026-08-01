class Chinelo:
    def __init__(self):
        self.__tamanho = 0
    
    def gettamanho(self):
        return self.__tamanho
    
    def settamanho(self, tamanho:int):
        self.__tamanho = tamanho

chinela = Chinelo()

while chinela.gettamanho() == 0:
    print("Digite sue tamanho de chinela")
    tamanho = int(input())
    if tamanho >= 20 and tamanho <= 50:
        if tamanho%2 == 0:
            chinela.settamanho(tamanho)
            print("Parabens, voce comprou uma chinela tamanho ",chinela.gettamanho()- 1,"-",chinela.gettamanho())