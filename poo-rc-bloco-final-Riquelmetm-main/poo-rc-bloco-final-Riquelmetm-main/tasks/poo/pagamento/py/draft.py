from abc import ABC, abstractmethod
class Pagamento(ABC):
    def __init__(self, valor:float, descricao:str):
        self.valor = valor
        self.descricao = descricao
    

    def resumo(self):
        print(f"Pagamento de R$ {self.valor}")

    def validarvalor(self):
        if self.valor <=0:
            raise ValueError("Valor negativo")
    
    @abstractmethod
    def processar(self):
        pass

class Pix(Pagamento):
    def __init__(self, valor:float, descricao:str, chave:str, banco:str):
        super().__init__(valor, descricao)
        self.chave = chave
        self.banco = banco
    
    def processar(self):
        print(f"Pagando pix produto de {self.descricao} para {self.chave} no banco {self.bancoo} valor de {self.valor}")


class Boleto(Pagamento):
    def __init__(self, vencimento:float ,nome:str ,valor:float, descricao:str, codigo:str):
        super().__init__(valor, descricao)
        self.codigo = codigo
        self.nome = nome
        self.vencimento = vencimento

