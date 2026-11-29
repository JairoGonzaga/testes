"""Testes gerados pela condição B2 (agente v2) para hef115_max_fill."""

import math

import pytest

from alvo import max_fill


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: capacidade 1 esvazia a grade em 6 descidas
    assert max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1) == 6


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: capacidade 2 esvazia a grade em 5 descidas
    assert max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2) == 5


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: grade sem água resulta em 0 descidas
    assert max_fill([[0, 0, 0], [0, 0, 0]], 5) == 0


def test_c4_r1():
    # [R1/normal] Uma única célula com água e capacidade 1 exige uma descida
    assert max_fill([[1]], 1) == 1


def test_c5_r1():
    # [R1/normal] Uma única célula vazia não exige descida
    assert max_fill([[0]], 1) == 0


def test_c6_r1():
    # [R1/normal] Uma linha com quatro unidades e capacidade 4 esvazia em uma descida
    assert max_fill([[1, 1, 1, 1]], 4) == 1


def test_c7_r1():
    # [R1/normal] Uma linha com quatro unidades e capacidade 3 exige duas descidas (arredondamento para cima)
    assert max_fill([[1, 1, 1, 1]], 3) == 2


def test_c8_r1():
    # [R1/normal] Poços com quantidades diferentes: linhas de 3 e 1 unidades, capacidade 2, dão 2 + 1 = 3 descidas
    assert max_fill([[1, 1, 1], [1, 0, 0]], 2) == 3


def test_c9_r1():
    # [R1/normal] Duas linhas completas de 10 unidades com capacidade 10: uma descida por poço
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 2


def test_c10_r1():
    # [R1/normal] Capacidade maior que a quantidade de água do poço ainda resulta em uma descida por poço não vazio
    assert max_fill([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 10) == 3


def test_c11_r1():
    # [R1/normal] Soma de descidas de vários poços com capacidade 3: linhas com 4, 3 e 0 unidades dão 2 + 1 + 0 = 3
    assert max_fill([[1, 1, 1, 1], [1, 1, 1, 0], [0, 0, 0, 0]], 3) == 3


def test_c12_r1():
    # [R1/normal] Grade de uma coluna com três linhas de uma unidade cada e capacidade 2
    assert max_fill([[1], [1], [1]], 2) == 3


def test_c13_r1():
    # [R1/normal] Grade de uma coluna com água em algumas linhas e capacidade 1
    assert max_fill([[0], [1], [0], [1], [1]], 1) == 3


def test_c14_r1():
    # [R1/normal] Capacidade 1 com grade cheia 2x2: uma descida por unidade de água
    assert max_fill([[1, 1], [1, 1]], 1) == 4


def test_c15_r1():
    # [R1/normal] Capacidade 5 com poço de 6 unidades exige duas descidas
    assert max_fill([[1, 1, 1, 1, 1, 1]], 5) == 2


def test_c16_r1():
    # [R1/fronteira] Menor grade possível (1 linha, 1 coluna) com capacidade mínima 1 e célula vazia
    assert max_fill([[0]], 1) == 0


def test_c17_r1():
    # [R1/fronteira] Capacidade mínima 1 com grade de vários poços com uma unidade cada
    assert max_fill([[1, 0], [0, 1]], 1) == 2


def test_c18_r1():
    # [R1/fronteira] Capacidade máxima 10 com poço de exatamente 10 unidades esvazia em uma descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 1


def test_c19_r1():
    # [R1/fronteira] Capacidade máxima 10 com poço de 11 unidades exige duas descidas
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 2


def test_c20_r1():
    # [R1/fronteira] Capacidade 9 com poço de 10 unidades exige duas descidas (um lado do limite de múltiplo)
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 9) == 2


def test_c21_r1():
    # [R1/fronteira] Capacidade 9 com poço de 9 unidades exige uma descida (outro lado do limite)
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1]], 9) == 1


def test_c22_r1():
    # [R1/fronteira] Grade de 100 linhas com uma unidade cada e capacidade 1 (limite superior de linhas)
    assert max_fill([[1]]*100, 1) == 100


def test_c23_r1():
    # [R1/fronteira] Grade de 100 linhas e 100 colunas toda vazia (limite superior de dimensões)
    assert max_fill([[0]*100]*100, 1) == 0


def test_c24_r1():
    # [R1/invalida] Capacidade zero viola a restrição 1 <= capacity
    with pytest.raises(Exception):
        max_fill([[1, 1]], 0)


def test_c25_r1():
    # [R1/invalida] Capacidade acima de 10 viola a restrição capacity <= 10
    with pytest.raises(Exception):
        max_fill([[1, 1]], 11)
