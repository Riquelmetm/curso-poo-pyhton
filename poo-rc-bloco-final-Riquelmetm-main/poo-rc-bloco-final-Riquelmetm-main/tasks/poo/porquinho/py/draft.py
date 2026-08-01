class Coin:
    C10 = None
    C25 = None
    C50 = None
    C100 = None

    def __init__(self,value:float, volume:int, label:str):
        self.value = value
        self.volume = volume
        self.label = label

    def __str__(self):
        return f"{self.value:.2f}:{self.volume}"

Coin.C10  = Coin(0.10, 1, "C10")  
Coin.C25  = Coin(0.25, 2, "C25")  
Coin.C50  = Coin(0.50, 3, "C50")  
Coin.C100 = Coin(1.0, 4, "C100")  

class Item:
    def __init__(self):
        self.label = ""
        self.volume = 0
    
    def setvolume(self, volume) -> float:
        self.volume = volume
        return
    
    def setlabel(self, label) -> str:
        self.label = label
        return

    def __str__(self):
        return f"{self.label}:{self.volume}"
    

class Pig:
    def __init__(self, volume:int):
        self.items: list[Item] = []
        self.coins: list[Coin] = []
        self.volumemax = volume
        self.broke = False
        
    def getvolume(self):
        if self.broke:
            return  0

        volume = 0
        for item in self.items:
            volume += item.volume
        
        for coin in self.coins:
            volume += coin.volume

        return volume
    
    def getvalue(self):
        value = 0
        for coin in self.coins:
            value += coin.value
        return value
    
    def addcoin(self, coin:Coin) -> bool:
        if self.broke:
            print("fail: the pig is broken")
            return False
        
        if self.getvolume() + coin.volume > self.volumemax:
            print("fail: the pig is full")
            return False
        
        self.coins.append(coin)
        return True

    def additem(self, item:Item) -> bool:
        if self.broke:
            print("fail: the pig is broken")
            return False
        if self.getvolume() + item.volume > self.volumemax:
            print("fail: the pig is full")
            return False
        
        self.items.append(item)
        return True




    def breakpig(self) -> bool:
        
        self.broke = not self.broke
        return True
    
    def extractitems(self):
        itens = []
        if not self.broke:
            print("fail: you must break the pig first")
            print("[]")
            return
        
        for item in self.items:
            itens.append(item)
        self.items.clear()
             
        itensimpri = "[" + ", ".join([str(i) for i in itens]) + "]"
        print(itensimpri)
        return


    def extractcoins(self):
        if not self.broke:
            print("fail: you must break the pig first")
            print("[]")
            return

        coins = []

        for item in self.coins:
            coins.append(item)
        self.coins.clear()

        coinsimpri = "[" + ", ".join([str(i) for i in coins]) + "]"
        print(coinsimpri)
        return
      
    def __str__(self):            
        moedas = ""
        if not self.coins:
            moedas = "[]"
        else:
            moedas = "[" + ", ".join([str(coin) for coin in self.coins]) + "]"
        
        if not self.items:
            itenss = "[]"
        else:
            itenss = "[" + ", ".join([str(item) for item in self.items]) + "]"
    

        state = f"{'intact' if not self.broke else 'broken'}"

        return f"state={state} : coins={moedas} : items={itenss} : value={self.getvalue():.2f} : volume={self.getvolume()}/{self.volumemax}"

       

      
pig = Pig(10)
item = Item()
while True:
    a= input()
    print("$" + a)
    b = a.split(" ")


    if b[0] == "show":
        print(pig)
    
    elif b[0] == "init":
        pig = Pig(int(b[1]))

    elif b[0] == "end":
        break

    elif b[0] == "addCoin":
        if b[1] == "10":
            pig.addcoin(Coin.C10)
        elif b[1] == "25":
            pig.addcoin(Coin.C25)
        elif b[1] == "50":
            pig.addcoin(Coin.C50)
        elif b[1] == "100":
            pig.addcoin(Coin.C100)

    elif b[0] == "addItem":
        if pig.broke:
            print("fail: the pig is broken")
        else:
            novoitem = Item()
            novoitem.setlabel(b[1])
            novoitem.setvolume(int(b[2]))
            pig.additem(novoitem)
    
    elif b[0] == "extractItems":
        pig.extractitems()

    elif b[0] == "extractCoins":
        pig.extractcoins()
    
    elif b[0] == "break":
        pig.breakpig()





    
