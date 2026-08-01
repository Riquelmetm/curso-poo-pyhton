class Operacao:
    def __init__(self, idd:int, nome:str, label:str, value:int):
        self.id = idd
        self.nome = nome
        self.label = label
        self.value = value


class Cliente:
    def __init__(self, nome:str, limite:int):
        self.__nome = nome
        self.__limite = limite
        self.__conta = []


class Agiota:
    def __init__(self):
        self.__clientes_ativos: list[Cliente] = []
        self.__clientes_morto: list[Cliente] = []
        self.__opera_ativos: list[Operacao] = []
        self.__opera_morto: list[Operacao] = []
        self.__idopera = 0


while True:
    a = input()
    print("$" + a)
    