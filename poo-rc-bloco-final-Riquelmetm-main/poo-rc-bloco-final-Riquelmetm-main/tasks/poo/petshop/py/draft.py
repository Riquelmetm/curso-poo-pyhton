class Pet:
    def __init__(self, idd:str, especie:str):
         self.idpet = idd
         self.especie = especie
         self.nume = 0
    
    def __str__(self):
        return f"{self.nume}:{self.idpet}:{self.especie}"


class Service:
    def __init__(self, idservice:str, price:float):
        self.idservice = idservice
        self.price = price
    
    def __str__(self):
        return f"{self.idservice}:{self.price}"
    

class Cliente:
    def __init__(self, cliente:str, nome:str):
        self.idcliente = cliente
        self.nome = nome
        self.pets: list[Pet] = []
    
    def addpeti(self, pet:Pet):
        for i in self.pets:
            if i.idpet == pet.idpet:
                print(f"fail: animal {pet.idpet} ja existe")
                return
        pet.nume = len(self.pets) + 1
        self.pets.append(pet)
        
    
    def __str__(self):
        saida_pets = ""
        for p in self.pets:
            saida_pets += f"[{str(p)}]" 
        if not self.pets:
            return f"{self.idcliente}:{self.nome}"
        else:
            return f"{self.idcliente}: {self.nome} {saida_pets}"
    

class Sale:
    def __init__(self, sale:int, cliente:str, pet:str, service:str):
        self.idsale = sale
        self.idcliente = cliente
        self.idpet = pet
        self.idservice = service
    
    def __str__(self):
        return f"{self.idsale}:{self.idcliente}:{self.idpet}:{self.idservice}"
    
class Clinica:
    def __init__(self):
        self.clientes: list[Cliente] = []
        self.pets: list[Pet] = []
        self.services: list[Service] = []
        self.sales: list[Sale] = []
        self.nextid = 0

    def adicionarcliente(self, idcli:str, nome:str):
        for i in self.clientes:
            if i.idcliente == idcli:
                print(f"fail: cliente {idcli} ja cadastrado.")
                return
        self.clientes.append(Cliente(idcli,nome))

    def addpet(self, cliente:str, idpet:str, especie:str):
        for i in self.clientes:
            if i.idcliente == cliente:
                i.addpeti(Pet(idpet, especie))
                return
        print("fail: cliente nao existe")
        return

    def venda(self, cliente:str, pet:str, service:str):
        for i in self.clientes:
            if i.idcliente == cliente:
                for j in i.pets:
                    if j.idpet == pet:
                        servico = Sale(self.nextid, cliente, pet, service)
                        for k in self.services:
                            if k.idservice == servico:
                                self.sales.append(servico)
                                self.nextid += 1
                                return
                        print("fail: servico nao existe")
                        return
                print("fail: pet nao existe")
                return
        print("fail: cliente nao existe")
        return


    def saldo(self):
        pass

    def removercliente(self,  cliente):
        for i in self.clientes:
            if i.idcliente == cliente:
                self.clientes.remove(i)
                return
    
    def adicionarservico(self, idservice:str, price:float):
        for i in self.services:
            if i.idservice == idservice:
                print("fail: servico ja existe")
                return
        self.services.append(Service(idservice, price))
    
    def listarservico(self):
        for i in self.services:
            print(i)


    def __str__(self):
        if not self.clientes:
            return ""
        return "\n".join([str(c) for c in self.clientes])
        


cliente = Cliente("","")
pet = Pet("","")
service = Service("", "")
sale = Sale("","","","")
clinica = Clinica()


while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break

    elif b[0] == "addcli":
        nome = b[2] + " " + b[3]
        clinica.adicionarcliente(b[1], nome)

    elif b[0] == "getcli":
        for i in clinica.clientes:
            if i.idcliente == b[1]:
                print(f"{i.idcliente}:{i.nome}")
    
    elif b[0] == "show":
        print(clinica)
    
    elif b[0] == "delcli":
        clinica.removercliente(b[1])

    elif b[0] == "addpet":
        clinica.addpet(b[1], b[2], b[3])


    elif b[0] == "addser":
        clinica.adicionarservico(b[1], float(b[2]))

    elif b[0] == "listser":
        clinica.listarservico()