"""Testes gerados pela condição B (agente) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: numeros de 1 digito que comecam ou terminam com 1 -> apenas o proprio 1
    assert starts_one_ends(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: 10-19 (10 numeros comecando com 1) mais x1 para x em 2-9 (8 numeros), total 18
    assert starts_one_ends(2) == 18


def test_c3_r1():
    # [R1/normal] n=3: comecam com 1 (100 numeros) mais terminam com 1 (90 numeros, excluindo os ja contados com 1 no inicio: 9*9=81); total 100+81=181
    assert starts_one_ends(3) == 180


def test_c4_r1():
    # [R1/normal] n=4: 1000 numeros comecando com 1 mais 900 terminando com 1 menos 90 que fazem ambos (1xx1 com xx de 2 digitos livres: 10*10 = 100 nao, sendo 1 x y 1 com x,y 0-9: 100 numeros) -> 1000 + 1000 - 100 = 1
    assert starts_one_ends(4) == 1800


def test_c5_r1():
    # [R1/fronteira] n=0 nao e inteiro positivo: a regra R1 nao define resultado para entrada fora de n-digitos positivos
    with pytest.raises(ValueError):
        starts_one_ends(0)


def test_c6_r1():
    # [R1/invalida] n negativo nao e inteiro positivo
    with pytest.raises(ValueError):
        starts_one_ends(-1)
