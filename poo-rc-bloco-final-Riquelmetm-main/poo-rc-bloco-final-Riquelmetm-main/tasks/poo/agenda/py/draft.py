class Fone:
    def __init__(self, id:str, numbe:str):
        self.__id = id
        self.__number = numbe

    def getid(self):
        return self.__id
    
    def getnumber(self):
        return self.__number

    def validar(self):
        validos = "0123456789()-.:"
        for c in self.__number:
            if c not in validos:
                return False
        return True

    
    def __str__(self):
        return f"{self.__id}:{self.__number}"


    
class Contato:
    def __init__(self, name:str):
        self.__favorito: bool = False
        self.__fones: list[Fone] = []
        self.__name = name
    

    def getfavorito(self):
        return self.__favorito
    

    def getName(self):
        return self.__name
    
    def getfones(self):
        listafone = []
        for i in self.__fones:
            listafone.append(i.getnumber())
        return str(listafone)
    
    def __str__(self):
        prefix = "@" if self.__favorito else "-"
        tel = [str(f) for f in self.__fones]

        return f"{prefix} {self.__name} [{', '.join(tel)}]"

    def adicionarfone(self, nom:str, num:str):
        self.__fones.append(Fone(nom, num))
        if self.__fones[-1].validar():
            return
        else:
            print("fail: invalid number")
            self.__fones.pop(-1)
            return
        
    def removerfone(self, indice):
        self.__fones.pop(indice)
    
    def fav(self):
        self.__favorito = not self.__favorito
    
class Agenda():
    def __init__(self):
        self.contatos: list[Contato] = []

    def __str__(self):
        agenda =  [str(x) for x in self.contatos]
        return "\n".join(agenda)
    

    def adicionarcontatoexistente(self, nome, telefones):
        for contato in self.contatos:
            if contato.getName() == nome:
                for f in telefones:
                    partes = f.split(":")
                    if len(partes) == 2:
                        contato.adicionarfone(partes[0], partes[1])
                return

    def getnumerocontatos(self):
        numeroscontato = []
        for i in self.contatos:
            numeroscontato

    def getnomecontato(self):   
        nomesagenda = []
        for i in self.contatos:
            nomesagenda.append(i.getName())
        return nomesagenda
    
    def adicioanar(self, contato:Contato):
        self.contatos.append(contato)
        self.contatos.sort(key=lambda x: x.getName())
    
    def removerfone(self, contato, indice):
        for lista in self.contatos:
            if lista.getName() == contato:
                lista.removerfone(indice)
                return
    

    def removercontato(self, contato):
        for lista in self.contatos:
            if lista.getName() == contato:
                self.contatos.remove(lista)
                return
    

    def search(self, letra:str):
        for i in self.contatos:
            if letra in i.getName() or letra in i.getfones():
                print(i)
        return

    def favoritarcontato(self, nome:str):
        for i in self.contatos:
            if i.getName() == nome:
                i.fav()
                return
    
    def favs(self):
        for i in self.contatos:
            if i.getfavorito():
                print(i)
        return

    


agenda = Agenda()
contato = Contato("")
fone = Fone("", "")

while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "end":
        break

    elif b[0] == "show":
        print(agenda)

    elif b[0] == "add":
        if b[1] in agenda.getnomecontato():
            agenda.adicionarcontatoexistente(b[1], b[2:])
        else:
            contato = Contato(b[1])
            agenda.adicioanar(contato)
            contar = len(b)
            if contar > 3:
                parte = b[2:]
                for x, i in enumerate(parte):
                    cont = i.split(":")
                    contato.adicionarfone(cont[0], cont[1])
            else:
                adc = b[2].split(":")
                contato.adicionarfone(adc[0], adc[1])
  
    elif b[0] == "rmFone":
        agenda.removerfone(b[1], int(b[2]))
    
    elif b[0] == "rm":
        agenda.removercontato(b[1])

    elif b[0] == "search":
        agenda.search(b[1])

    elif b[0] == "tfav":
        agenda.favoritarcontato(b[1])

    elif b[0] == "favs":
        agenda.favs()
        

