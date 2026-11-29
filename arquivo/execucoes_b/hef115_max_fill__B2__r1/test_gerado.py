"""Testes gerados pela condição B2 (agente v2) para hef115_max_fill."""

import math

import pytest

from alvo import max_fill


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grid 3x4 com capacidade 1 deve dar 6 descidas de balde
    assert max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1) == 6


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: grid 4x4 com capacidade 2 deve dar 5 descidas
    assert max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2) == 5


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: grid sem água deve dar 0 descidas
    assert max_fill([[0, 0, 0], [0, 0, 0]], 5) == 0


def test_c4_r1():
    # [R1/normal] Grid com uma única célula com água e capacidade 1 deve dar 1 descida
    assert max_fill([[1]], 1) == 1


def test_c5_r1():
    # [R1/normal] Grid com uma única célula vazia deve dar 0 descidas
    assert max_fill([[0]], 1) == 0


def test_c6_r1():
    # [R1/normal] Uma linha com 4 unidades e capacidade 2 deve dar 2 descidas (divisão exata)
    assert max_fill([[1, 1, 1, 1]], 2) == 2


def test_c7_r1():
    # [R1/normal] Uma linha com 5 unidades e capacidade 2 deve dar 3 descidas (arredondamento para cima)
    assert max_fill([[1, 1, 1, 1, 1]], 2) == 3


def test_c8_r1():
    # [R1/normal] Duas linhas independentes, cada uma com 3 unidades e capacidade 2: cada poço exige 2 descidas, total 4
    assert max_fill([[1, 1, 1], [1, 1, 1]], 2) == 4


def test_c9_r1():
    # [R1/normal] Capacidade maior que o conteúdo de cada poço: cada poço com água exige uma descida
    assert max_fill([[1, 0, 1], [0, 1, 0]], 10) == 3


def test_c10_r1():
    # [R1/normal] Capacidade 1 com todas as células cheias: número de descidas igual ao número de células com água
    assert max_fill([[1, 1], [1, 1]], 1) == 4


def test_c11_r1():
    # [R1/normal] Poço com 7 unidades e capacidade 3 deve dar 3 descidas (7/3 arredondado para cima)
    assert max_fill([[1, 1, 1, 1, 1, 1, 1]], 3) == 3


def test_c12_r1():
    # [R1/normal] Poços com quantidades diferentes (3, 1, 0) e capacidade 2: 2 + 1 + 0 = 3 descidas
    assert max_fill([[1, 1, 1], [1, 0, 0], [0, 0, 0]], 2) == 3


def test_c13_r1():
    # [R1/fronteira] Grid de uma única linha vazia com capacidade no limite inferior 1 deve dar 0
    assert max_fill([[0, 0, 0, 0]], 1) == 0


def test_c14_r1():
    # [R1/fronteira] Capacidade no limite superior 10 com poço de 10 unidades deve dar 1 descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 1


def test_c15_r1():
    # [R1/fronteira] Capacidade 10 com poço de 11 unidades deve dar 2 descidas (logo acima do limite de uma descida)
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 2


def test_c16_r1():
    # [R1/fronteira] Capacidade 9 com poço de 10 unidades deve dar 2 descidas (imediatamente acima do múltiplo)
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 9) == 2


def test_c17_r1():
    # [R1/fronteira] Grid no tamanho mínimo 1x1 com a única célula cheia e capacidade 10 deve dar 1
    assert max_fill([[1]], 10) == 1


def test_c21_r1():
    # [R1/normal] Matriz com padrão diagonal e capacidade 3: poços com 1, 2 e 3 unidades geram 1 + 1 + 1 = 3 descidas
    assert max_fill([[1, 0, 0], [1, 1, 0], [1, 1, 1]], 3) == 3


def test_c22_r1():
    # [R1/invalida] Capacidade igual a zero viola a restrição 1 <= capacity
    with pytest.raises(ValueError):
        max_fill([[1, 0], [0, 1]], 0)


def test_c23_r1():
    # [R1/invalida] Capacidade acima do máximo 10 viola a restrição de capacidade
    with pytest.raises(ValueError):
        max_fill([[1, 0], [0, 1]], 11)
