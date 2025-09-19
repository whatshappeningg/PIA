from Tarea57.main import alien, posiciones
import pytest

aliens = []
W = alien('Wonder', 3, 2)
aliens.append(W)
G = alien('Guerra', 2, 3)
aliens.append(G)

def test_lista():
    assert posiciones(aliens) == [('Wonder', (3,2)), ('Guerra', (2,3))]