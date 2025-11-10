from Tarea53.main import BlackJack
import pytest

mano1 = ['A', 'J']
mano2 = ['K', '10', 'A']
mano3 = ['3', '5', '3', 'Q']

def test_bien():
    assert BlackJack.CalculoPtos(BlackJack,mano1) == 21
    assert BlackJack.CalculoPtos(BlackJack,mano2) == 21
    assert BlackJack.CalculoPtos(BlackJack,mano3) == 21
