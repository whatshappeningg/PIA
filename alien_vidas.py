class alien:
    def __init__(self, name, x, y):
        self.name = name
        self.mark = name[0]
        self.x = x
        self.y = y
        self.posicion = (x,y)
        self.health = 5
        self.alcance = [(3,3), (2,4)]

    def PV(self):
        PV = []
        for vida in range(self.health):
                PV.append('x')
        return PV

    def hit(self, aliens):

        alcanzables = [a for a in aliens if a.posicion in self.alcance and a.name != self.name]
        print('Aliens dentro de alcance:')
        print([a.name for a in alcanzables])

        piu = True
        while piu:

            print('\n¿A qué alien quieres atacar?')
            picked_alien = input().title()
            if picked_alien == self.name:
                print('No te puedes atacar a tí mismo.')

            elif picked_alien not in [a.name for a in alcanzables]:
                print(f'Este alien no está a la vista.')

            else:
                hurt_alien = [a for a in alcanzables if a.name == picked_alien][0]
                print(f'Puntos de daño a {hurt_alien.name}:')
                daño = input()
                if daño == '': daño = 1
                hurt_alien.health -= int(daño)
                piu = False

        @property
        def health(self):
            return self._health
        @health.setter
        def set_health(self, health):
            self.health = health

    def is_alive(self):
        alife = True
        if self.health <= 0:
            alife = False
        return alife

    def collision(self,rock):
        pass

def visual(aliens):
    for alien in aliens:
        print(f'{alien.name}: {alien.PV()}')
    

if __name__ == "__main__":
    jugando = True
    aliens = []

    W = alien('Wonder', 3, 2)
    aliens.append(W)

    G = alien('Guerra', 3, 3)
    aliens.append(G)

    P = alien('Pukka', 2, 4)
    aliens.append(P)

    while jugando:
        for player in aliens:
            visual(aliens)
            print(f'\nJugando con {player.name}\nH: Hit\nA: ¿Vivo o muerto?\nP: Saltar turno\nE: Exit')
            action = input().upper()

            if action == 'H':
                player.hit(aliens)
            elif action == 'A':
                vivo = player.is_alive()
                if vivo:
                    print(f'¡{player.name} está vivo!\nVida: {player.health}')
                else:
                    print(f'{player.name} está muerto...\nVida: {player.health}')
            elif action == 'P':
                pass
            elif action == 'E':
                jugando = False
                break

