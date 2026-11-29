"""Testes gerados pela condição B (agente) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2 deve retornar fatores primos repetidos na ordem crescente
    assert factorize(8) == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5 com fator repetido
    assert factorize(25) == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7, fatores distintos em ordem crescente
    assert factorize(70) == [2, 5, 7]


def test_c4_r1():
    # [R1/fronteira] Menor número primo: 2 é fator de si mesmo e deve aparecer uma única vez
    assert factorize(2) == [2]


def test_c5_r1():
    # [R1/normal] Número primo ímpar: o próprio número é o único fator primo
    assert factorize(13) == [13]


def test_c6_r1():
    # [R1/normal] Potência de um primo com expoente alto: 2^10 deve listar o fator 2 dez vezes
    assert factorize(1024) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]


def test_c7_r1():
    # [R1/normal] Fatores primos repetidos com ordenação crescente mesmo quando o primo maior aparece antes na fatoração natural: 12 = 2*2*3
    assert factorize(12) == [2, 2, 3]


def test_c8_r1():
    # [R1/normal] Produto dos fatores retornados deve ser igual ao número de entrada: 360 = 2*2*2*3*3*5
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_c9_r1():
    # [R1/normal] Número grande composto de vários primos, verificando que o produto dos fatores reconstrói a entrada
    assert factorize(123456) == [2, 2, 2, 2, 2, 2, 3, 643]
