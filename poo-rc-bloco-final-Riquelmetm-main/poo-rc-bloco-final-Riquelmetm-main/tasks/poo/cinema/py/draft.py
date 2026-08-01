class Cliente:
    def __init__(self, id:str, fone:int):
        self.id = id
        self.fone = fone

    def retornar(self):
        return self.id

    def __str__(self):
        return f"{self.id}:{self.fone}"

class sala:
    def __init__(self, seats:int):
        self.seats: list[Cliente | None] = [None] * seats
        
    def __str__(self):
        assento = ["-" if i is None else f"{i.id}:{i.fone}" for i in self.seats]
        return f"[{" ".join(assento)}]"
    
    def reserva(self, cliente:Cliente, assento:int):
        quant = len(self.seats)
        if assento > quant:
            print("fail: cadeira nao existe")
            return 


        for i in self.seats:
            if i is None:
                continue
            elif i.id == cliente.id:
                print("fail: cliente ja esta no cinema")
                return
        
        if self.seats[assento] is not None:
            print("fail: cadeira ja esta ocupada")
            return
        
        self.seats[assento] = cliente
        return 
    
    def cancel(self, indice:str):
        for i in self.seats:
            if i is None:
                continue
            elif i.id == indice:
                self.seats[self.seats.index(i)] = None
                return
            
        else:
            print("fail: cliente nao esta no cinema")
            return
    
    

sal = sala(0)
cliente = Cliente("",0)

while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break

    elif b[0] == "init":
        sal = sala(int(b[1]))
        

    elif b[0] == "show":
        print(sal)
    
    elif b[0] == "reserve":
        cliente = Cliente(b[1], int(b[2]))
        sal.reserva(cliente, int(b[3]))
    
    elif b[0] == "cancel":
        sal.cancel(b[1])

