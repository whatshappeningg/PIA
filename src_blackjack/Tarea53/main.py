from random import randint

class BlackJack():
    def __init__(self):
        self.baraja = ['A','J','Q','K','2','3','4','5','6','7','8','9', '10'] * 4
        self.manoJugador = []
        self.ptosJugador = 0
        self.manoBanca = []
        self.ptosBanca = 0
        self.abanico = ''
        self.ronda = 1
    

    def RepartirCarta(self):
        aleatorio = randint(0,len(self.baraja)-1)
        return self.baraja.pop(aleatorio)

    def inicio(self):
        self.baraja = ['A','J','Q','K','2','3','4','5','6','7','8','9', '10'] * 4
        self.manoJugador = []
        self.ptosJugador = 0
        self.manoBanca = []
        self.ptosBanca = 0
        self.abanico = ''
        self.ronda = 1

        for contador in range(2):
            self.manoJugador.append(self.RepartirCarta())
            self.manoBanca.append(self.RepartirCarta())

        self.abanico = f'  _   _\n |{self.manoJugador[0]}| |{self.manoJugador[1]}|\n'

        self.mesa()

    def CalculoPtos(self, mano):
        ptos = 0
        for carta in mano:
            if carta in ['J', 'Q', 'K']:
                ptos += 10
            elif carta == 'A':
                if ptos <= 10:
                    ptos += 11
                else:
                    ptos += 1
            else:
                ptos += int(carta)
        return ptos

    def mesa(self):
        jugando = True
        while jugando:
            print('\nPuntuación de la banca: ??')
            print(f'  _   _\n |{self.manoBanca[0]}| |?|\n\n')

            print(self.abanico)
            print(f'Puntuación del jugador: {self.CalculoPtos(self.manoJugador)}\n')

            if self.CalculoPtos(self.manoJugador) > 21:
                self.final()
            else:
                print('¿Otra carta? (S/N)')
                carta = input().upper()
                if carta == 'N':
                    jugando = False
                    self.final()
                else:
                    self.manoJugador.append(self.RepartirCarta())
                    self.ronda += 1
                    self.abanico = self.abanico + f'  _\n |{self.manoJugador[self.ronda]}|\n'

    def final(self):
        ptosJ = self.CalculoPtos(self.manoJugador)
        ptosB = self.CalculoPtos(self.manoBanca)

        if ptosJ > 21 or ptosB > ptosJ:
            print(f'\nPuntuación de la banca: {ptosB}')
            print(f'  _   _\n |{self.manoBanca[0]}| |{self.manoBanca[1]}|\n\n')

            print(self.abanico)
            print(f'Puntuación del jugador: {self.CalculoPtos(self.manoJugador)}')
            print('¡Has perdido!\n')

        else:
            print(f'\nPuntuación de la banca: {ptosB}')
            print(f'  _   _\n |{self.manoBanca[0]}| |{self.manoBanca[1]}|\n\n')

            print(self.abanico)
            print(f'Puntuación del jugador: {self.CalculoPtos(self.manoJugador)}')
            print('¡Has ganado!\n')

        print('¿Otra ronda? (S/N)')
        res = input().upper()
        if res == 'S':
            print('__________________________________________________')
            self.inicio()
        else:
            exit()

if __name__ == "__main__":
    
    juego = BlackJack()
    juego.inicio()