class Relogio:
    def __init__(self):
        self.__hora = 0
        self.__minuto = 0
        self.__segundo = 0
    
    def gethora (self):
        return self.__hora
    
    def getminuto(self):
        return self.__minuto

    def getsegundo(self):
        return self.__segundo
    
    def sethora(self, hora:int):
        if hora > 23:
            print("fail: hora invalida")     
            return  
        else:
            self.__hora = hora
        return

    def setminuto(self, minuto: int):
        if minuto > 59:
            print("fail: minuto invalido")
            return
        else:
            self.__minuto = minuto
        return
    
    def setsegundo(self, segundo:int):
        if segundo > 59:
            print("fail: segundo invalido")
            return
        else:
            self.__segundo = segundo
        return

    def nextsecond(self):
        self.__segundo += 1
        if self.__segundo > 59:
            self.__segundo = 0
            self.__minuto += 1

        if self.__minuto > 59:
            self.__minuto = 0
            self.__hora += 1
        
        if self.__hora > 23:
            self.__hora = 0

    def __str__(self) -> str:
        return f"{self.__hora:02}:{self.__minuto:02}:{self.__segundo:02}"
relogio = Relogio()
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")

    if b[0] == "show":
        print(relogio)
    
    elif b[0] == "end":
        break

    elif b[0] == "set":
        
        hora = int(b[1])
        minuto = int(b[2])
        segundo = int(b[3])

        relogio.sethora(hora)
        relogio.setminuto(minuto)
        relogio.setsegundo(segundo)
    
    elif b[0] == "next":
        relogio.nextsecond()
    
    elif b[0] == "init":
        hora = int(b[1])
        minuto = int(b[2])
        segundo = int(b[3])


        if hora > 23:
            print("fail: hora invalida")
            relogio.sethora(0)
        else:
            relogio.sethora(hora)

        if minuto > 59:
            print("fail: minuto invalido")
            relogio.setminuto(0)
        else:
            relogio.setminuto(minuto)

        if segundo > 59:
            print("fail: segundo invalido")
            relogio.setsegundo(0)
        else:
            relogio.setsegundo(segundo)


        