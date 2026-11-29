"""Testes gerados pela condição B (agente) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2, fatores repetidos conforme multiplicidade
    assert factorize(8) == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5, fator primo repetido duas vezes
    assert factorize(25) == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7, fatores em ordem crescente sem repetição
    assert factorize(70) == [2, 5, 7]


def test_c4_r1():
    # [R1/fronteira] Número primo retorna ele mesmo como único fator
    assert factorize(13) == [13]


def test_c5_r1():
    # [R1/fronteira] Entrada 2, menor primo, retorna [2]
    assert factorize(2) == [2]


def test_c6_r1():
    # [R1/normal] Fatores em ordem do menor para o maior, mesmo que o número tenha fatores grandes e pequenos misturados
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_c7_r1():
    # [R1/normal] Potência de 2 com multiplicidade alta
    assert factorize(1024) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]


def test_c8_r1():
    # [R1/normal] Produto de todos os fatores retornados deve ser igual à entrada (verificado com valor concreto 1001 = 7*11*13)
    assert factorize(1001) == [7, 11, 13]


def test_c9_r1():
    # [R1/fronteira] Entrada grande com fatores primos repetidos e produto igual à entrada
    assert factorize(2**20 * 3**5) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3]
