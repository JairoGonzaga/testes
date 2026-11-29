"""Testes gerados pela condição B (agente) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2, fatores repetidos conforme multiplicidade, ordem crescente
    assert factorize(8) == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5, fator primo repetido
    assert factorize(25) == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7, fatores distintos em ordem crescente
    assert factorize(70) == [2, 5, 7]


def test_c4_r1():
    # [R1/normal] Número primo retorna ele mesmo como único fator
    assert factorize(13) == [13]


def test_c5_r1():
    # [R1/normal] Ordenação crescente quando o maior fator aparece antes na decomposição natural: 12 = 2*2*3
    assert factorize(12) == [2, 2, 3]


def test_c6_r1():
    # [R1/normal] Potência de primo com multiplicidade: 2^5 = 32
    assert factorize(32) == [2, 2, 2, 2, 2]


def test_c7_r1():
    # [R1/normal] Produto dos fatores é igual à entrada: 360 = 2*2*2*3*3*5
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_c8_r1():
    # [R1/fronteira] Menor entrada válida 2 (menor primo) retorna [2]
    assert factorize(2) == [2]


def test_c9_r1():
    # [R1/fronteira] Entrada 3 (primo ímpar pequeno) retorna [3]
    assert factorize(3) == [3]


def test_c10_r1():
    # [R1/normal] Entrada grande com fatores primos: 2^10 * 3^2 retorna fatores na ordem crescente com multiplicidade
    assert factorize(9216) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3]


def test_c11_r1():
    # [R1/normal] Produto dos fatores retornados é igual à entrada para um número composto com primo grande: 2*1000003
    assert factorize(2000006) == [2, 1000003]
