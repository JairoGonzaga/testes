"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2, fatores repetidos conforme multiplicidade
    r = factorize(8)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5
    r = factorize(25)
    assert type(r).__name__ == 'list'
    assert r == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7, ordem crescente
    r = factorize(70)
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 7]


def test_c4_r1():
    # [R1/normal] Número primo: deve retornar lista com ele mesmo
    r = factorize(7)
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/normal] Potência de 2 com expoente maior: 2^5 = 32
    r = factorize(32)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2, 2]


def test_c6_r1():
    # [R1/normal] Fatores primos distintos com multiplicidade: 12 = 2*2*3
    r = factorize(12)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 3]


def test_c7_r1():
    # [R1/normal] Ordem crescente com fatores grandes e pequenos misturados: 90 = 2*3*3*5
    r = factorize(90)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 3, 5]


def test_c8_r1():
    # [R1/normal] Potência de primo ímpar repetida: 27 = 3*3*3
    r = factorize(27)
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3]


def test_c9_r1():
    # [R1/normal] Produto de todos os fatores deve ser igual à entrada: 360 = 2*2*2*3*3*5
    r = factorize(360)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 3, 3, 5]


def test_c10_r1():
    # [R1/normal] Primo grande pequeno: 97
    r = factorize(97)
    assert type(r).__name__ == 'list'
    assert r == [97]


def test_c11_r1():
    # [R1/normal] Composto com dois primos distintos e multiplicidade: 45 = 3*3*5
    r = factorize(45)
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 5]


def test_c12_r1():
    # [R1/fronteira] Menor número válido, 2 (primo mínimo)
    r = factorize(2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c13_r1():
    # [R1/fronteira] Próximo ao limite inferior: 3
    r = factorize(3)
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c14_r1():
    # [R1/fronteira] Primeiro composto: 4 = 2*2
    r = factorize(4)
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c15_r1():
    # [R1/fronteira] Entrada 1 (fronteira da unidade, sem fatores primos)
    r = factorize(1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] Quadrado de primo: 49 = 7*7, fronteira de fatores iguais
    r = factorize(49)
    assert type(r).__name__ == 'list'
    assert r == [7, 7]


def test_c17_r1():
    # [R1/fronteira] Par de primos consecutivos produto: 6 = 2*3
    r = factorize(6)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c18_r1():
    # [R1/invalida] Entrada zero: fora do domínio dos inteiros positivos
    r = factorize(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/invalida] Entrada negativa: fora do domínio dos inteiros positivos
    r = factorize(-12)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/invalida] Entrada não inteira (float): fora do domínio declarado
    r = factorize(8.5)
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([8.5], rel=1e-06, abs=1e-06)
