class alien:
    def __init__(self, nombre, x, y):
        self.nombre = nombre
        self.marca = nombre[0]
        self.x = x
        self.y = y
        self.posicion = (x,y)
        self.health = 5
        self.alcance = [(x-1, y-1), (x, y-1), (x+1, y-1),
                        (x-1, y+1), (x, y+1), (x+1, y+1),
                        (x-1, y), (x+1, y)
                        ]
        
    def teletransporte(self, map):
        Nocupado = True

        while Nocupado:
            print(f'Alien {self.nombre} seleccione columna (0-7):')
            y = int(input())
            print(f'Alien {self.nombre} seleccione fila (0-4):')
            x = int(input())

            if y not in range(8) or x not in range(5):
                print('Fuera de rango.')

            if map[x][y] == ' ':
                Nocupado = False
            else:
                print('Posición ocupada.')

        self.x = x
        self.y = y
        self.posicion = (x,y)
        self.alcance = [(x-1, y-1), (x, y-1), (x+1, y-1),
                        (x-1, y+1), (x, y+1), (x+1, y+1),
                        (x-1, y), (x+1, y)
                        ]

    def hit(self, aliens):

        alcanzables = []
        alcanzables = [a for a in aliens if a.posicion in self.alcance and a.nombre != self.nombre]
        if alcanzables == []:
            print('No hay aliens dentro de alcance.')
            print('\nEnter para continuar.')
            b = input()

        else:
            print('Aliens dentro de alcance:')
            print([a.nombre for a in alcanzables])

            piu = True
            while piu:

                print('\n¿A qué alien quieres atacar?')
                picked_alien = input().title()
                if picked_alien == self.nombre:
                    print('No te puedes atacar a tí mismo.')

                elif picked_alien not in [a.nombre for a in alcanzables]:
                    print('Este alien no está a la vista.')

                else:
                    hurt_alien = [a for a in alcanzables if a.nombre == picked_alien][0]
                    print(f'Puntos de daño a {hurt_alien.nombre}:')
                    daño = input()
                    if daño == '': daño = 1
                    hurt_alien.health -= int(daño)
                    piu = False

    def is_alive(self):
        alife = True
        if self.health <= 0:
            alife = False
        return alife

    def collision(self,rock):
        pass

def mapa(aliens):
    print('\n')
    mapa = [[' ' for i in range(8)]for i in range(5)]
    for player in aliens:   
        mapa[player.x][player.y] = player.marca
    for i in mapa:
        print('.'.join(i))
    return mapa

def posiciones(aliens):
    posiciones = []
    for alien in aliens:
        posiciones.append((alien.nombre, alien.posicion))
    return posiciones

def juego(aliens):
    on = True

    while on:
        for player in aliens:
                map = mapa(aliens)
                print(f'\nJugando con el alien {player.nombre} ({player.marca})')
                print('''\nOpciones:
            T: Teletransporte
            H: Hit
            A: ¿Vivo o muerto?
            P: Posiciones
            E: Exit''')
                action = input().upper()
                
                if action == 'T':
                    player.teletransporte(map)

                if action == 'H':
                    player.hit(aliens)

                if action == 'A':
                    vivo = player.is_alive()
                    if vivo:
                        print(f'¡{player.nombre} está vivo!\nVida: {player.health}')
                    else:
                        print(f'{player.nombre} está muerto...\nVida: {player.health}')
                    print('\nEnter para continuar.')
                    b = input()

                if action == 'P':
                    lista_posiciones = posiciones(aliens)
                    print(lista_posiciones)
                    print('\nEnter para continuar.')
                    b = input()

                if action == 'E':
                    on = False
                    break


if __name__ == "__main__":

    aliens = []

    W = alien('Wonder', 3, 2)
    aliens.append(W)
    
    G = alien('Guerra', 4, 7)
    aliens.append(G)

    P = alien('Pukka', 2, 2)
    aliens.append(P)

    juego(aliens)