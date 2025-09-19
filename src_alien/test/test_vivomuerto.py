from Tarea57.main import alien
import pytest

W = alien('Wonder', 3, 2)
G = alien('Guerra', 2, 3)

def test_vivo():
    W.health = 5
    G.health = 1
    assert alien.is_alive(W)
    assert alien.is_alive(G)

def test_muerto():
    W.health = 0
    G.health = -3
    assert alien.is_alive(W) == False
    assert alien.is_alive(G) == False