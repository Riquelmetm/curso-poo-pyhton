class Player:
    def __init__(self, lab:int) -> None:
        self.label = lab
        self.pos = 0
        self.free = True
    def __str__(self):
        return f"player{self.label}: {self.pos}"



class Board:
    def __init__(self, boar:int):
        self.traplist = [None] * (boar +1)
        self.trapnum = []
        self.players: list[Player | None] = []
        self.running = True
        self.boardsize = boar
        self.trilha = ["."] * (boar +1)
        self.turno = 0
    
    def adicionarplay(self, k:Player| None):
        self.players.append(k)
    
    def adicionartrap(self, num:int):
        self.traplist[num] = "x"
        self.trapnum.append(num)
    
    def __str__(self) -> str:
        linhas = []

        for player in self.players:
            trilha = ["."] * (self.boardsize + 1)
            trilha[player.pos] = str(player.label)
            linhas.append(f"player{player.label}: {''.join(trilha)}")

        trap = ["." if p is None else "x" for p in self.traplist]
        linhas.append(f"traps__: {''.join(trap)}")

        return "\n".join(linhas)

    def roll(self, value:int):
        jogador = self.players[self.turno]
        if not self.running:
            print("game is over")
            return
        if not jogador.free:

            if value %2 == 0:
                jogador.free = True
                print(f"player{jogador.label} se libertou")
                self.turno = (self.turno + 1) % len(self.players)
                return
            else:
                print(f"player{jogador.label} continua preso")
                self.turno = (self.turno + 1) % len(self.players)
                return
        jogador.pos += value
        if jogador.pos >= self.boardsize:
            jogador.pos = self.boardsize
            print(f"player{jogador.label} ganhou")
            self.running = False
            return  
            
        print(f"player{jogador.label} andou para {jogador.pos}")

        if jogador.pos in self.trapnum:
            print(f"player{jogador.label} caiu em uma armadilha")
            jogador.free = False
            self.turno = (self.turno + 1) % len(self.players)
            return
            
        self.turno = (self.turno + 1) % len(self.players)





player = Player(0)
board = Board(0)
while True:
    a = input()
    print("$" + a)
    b = a.split(" ")
    if b[0] == "end":
        break

    elif b[0] == "show":
        print(board)

    elif b[0] == "init":
        board = Board(int(b[2]))
        x = int(b[1])
        for i in range(1,x+1 ):
            player = Player(i)
            board.adicionarplay(player)

    elif b[0] == "addTrap":
        num = int(b[1])
        board.adicionartrap(num)


    elif b[0] == "roll":
        board.roll(int(b[1]))
