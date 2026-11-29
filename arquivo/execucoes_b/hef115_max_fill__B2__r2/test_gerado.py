"""Testes gerados pela condição B2 (agente v2) para hef115_max_fill."""

import math

import pytest

from alvo import max_fill


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grid 3x4 com capacidade 1 resulta em 6 descidas de balde
    assert max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1) == 6


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: grid 4x4 com capacidade 2 resulta em 5 descidas de balde
    assert max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2) == 5


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: grid sem água resulta em 0 descidas
    assert max_fill([[0, 0, 0], [0, 0, 0]], 5) == 0


def test_c4_r1():
    # [R1/normal] Grid de uma única célula com água e capacidade 1 exige uma descida
    assert max_fill([[1]], 1) == 1


def test_c5_r1():
    # [R1/normal] Grid de uma única célula vazia resulta em 0 descidas
    assert max_fill([[0]], 1) == 0


def test_c6_r1():
    # [R1/normal] Um poço com 1 unidade e capacidade 10 é esvaziado em uma única descida
    assert max_fill([[1]], 10) == 1


def test_c7_r1():
    # [R1/normal] Um poço com 5 unidades e capacidade 5 é esvaziado em uma descida
    assert max_fill([[1, 1, 1, 1, 1]], 5) == 1


def test_c8_r1():
    # [R1/normal] Um poço com 5 unidades e capacidade 2 precisa de 3 descidas (ceil(5/2))
    assert max_fill([[1, 1, 1, 1, 1]], 2) == 3


def test_c9_r1():
    # [R1/normal] Um poço com 7 unidades e capacidade 3 precisa de 3 descidas (ceil(7/3))
    assert max_fill([[1, 1, 1, 1, 1, 1, 1]], 3) == 3


def test_c10_r1():
    # [R1/normal] Cada poço é esvaziado independentemente: dois poços com 1 unidade cada exigem 2 descidas
    assert max_fill([[1], [1]], 1) == 2


def test_c11_r1():
    # [R1/normal] Poços com quantidades distintas somam o total de ceil(quantidade/capacidade) por poço
    assert max_fill([[1, 1, 1], [1, 1, 0], [1, 0, 0]], 2) == 4


def test_c12_r1():
    # [R1/normal] Poço cheio em uma linha com capacidade igual ao tamanho da linha exige uma descida
    assert max_fill([[1, 1, 1, 1]], 4) == 1


def test_c13_r1():
    # [R1/normal] Poço com unidade no meio da linha é esvaziado normalmente
    assert max_fill([[0, 1, 0]], 1) == 1


def test_c14_r1():
    # [R1/fronteira] Limite inferior de capacidade (1) com grid de 1 célula vazia
    assert max_fill([[0]], 1) == 0


def test_c15_r1():
    # [R1/fronteira] Limite superior de capacidade (10) com 10 unidades em um poço exige 1 descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 1


def test_c16_r1():
    # [R1/fronteira] Limite superior de capacidade (10) com 11 unidades exige 2 descidas, logo acima do limite de uma descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 2


def test_c17_r1():
    # [R1/fronteira] Limite inferior de capacidade (1): cada unidade exige uma descida
    assert max_fill([[1, 1, 1, 1]], 1) == 4


def test_c18_r1():
    # [R1/fronteira] Grid de 1 coluna com 2 linhas: cada linha é um poço com 1 unidade e capacidade 1 exige 2 descidas
    assert max_fill([[1], [1]], 1) == 2


def test_c19_r1():
    # [R1/fronteira] Grid de uma linha com 10 colunas, 10 unidades e capacidade 10 exige 1 descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 1


def test_c20_r1():
    # [R1/fronteira] Grid de uma linha com 10 colunas, 10 unidades e capacidade 1 exige 10 descidas
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 1) == 10


def test_c21_r1():
    # [R1/fronteira] Grid 10x10 totalmente vazio com capacidade 1 retorna 0 descidas
    assert max_fill([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], 1) == 0


def test_c22_r1():
    # [R1/normal] Poço com 9 unidades e capacidade 4 exige 3 descidas (ceil(9/4))
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1]], 4) == 3


def test_c23_r1():
    # [R1/invalida] Lista de grid vazia (zero linhas) está fora da restrição grid.length >= 1
    with pytest.raises(ValueError):
        max_fill([], 1)


def test_c24_r1():
    # [R1/invalida] Capacidade igual a 0 está fora da restrição capacity >= 1
    with pytest.raises(ValueError):
        max_fill([[1, 1]], 0)


def test_c25_r1():
    # [R1/invalida] Capacidade igual a 11 está fora da restrição capacity <= 10
    with pytest.raises(ValueError):
        max_fill([[1, 1]], 11)
