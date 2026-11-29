"""Testes gerados pela condição B2 (agente v2) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2 retorna [2, 2, 2]
    assert factorize(8) == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5 retorna [5, 5]
    assert factorize(25) == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7 retorna [2, 5, 7] em ordem crescente
    assert factorize(70) == [2, 5, 7]


def test_c4_r1():
    # [R1/fronteira] Menor entrada válida 2 (primo) retorna [2]
    assert factorize(2) == [2]


def test_c5_r1():
    # [R1/normal] Primo ímpar 3 retorna [3] (fatoração de um único fator)
    assert factorize(3) == [3]


def test_c6_r1():
    # [R1/normal] Primo maior 97 retorna [97]
    assert factorize(97) == [97]


def test_c7_r1():
    # [R1/normal] Potência de 2: 16 = 2^4 retorna quatro 2s
    assert factorize(16) == [2, 2, 2, 2]


def test_c8_r1():
    # [R1/normal] Potência de 3: 27 = 3^3 retorna três 3s
    assert factorize(27) == [3, 3, 3]


def test_c9_r1():
    # [R1/normal] Fatores repetidos e primos distintos: 12 = 2*2*3
    assert factorize(12) == [2, 2, 3]


def test_c10_r1():
    # [R1/normal] 360 = 2^3*3^2*5 retorna fatores em ordem crescente com repetições
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_c11_r1():
    # [R1/normal] Número com fator primo grande: 2*3*101 = 606
    assert factorize(606) == [2, 3, 101]


def test_c12_r1():
    # [R1/normal] Quadrado de primo: 49 = 7*7
    assert factorize(49) == [7, 7]


def test_c13_r1():
    # [R1/normal] Produto dos fatores deve ser igual à entrada: 1001 = 7*11*13
    assert factorize(1001) == [7, 11, 13]


def test_c14_r1():
    # [R1/normal] Número grande composto: 2^10 = 1024
    assert factorize(1024) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]


def test_c15_r1():
    # [R1/normal] Fator 2 repetido seguido de primos maiores: 2*2*2*3*5*7 = 420
    assert factorize(420) == [2, 2, 3, 5, 7]


def test_c16_r1():
    # [R1/fronteira] Par do limite inferior: 4 = 2*2 (menor composto)
    assert factorize(4) == [2, 2]


def test_c17_r1():
    # [R1/fronteira] Entrada 1 (unidade, sem fatores primos) retorna lista vazia
    assert factorize(1) == []


def test_c18_r1():
    # [R1/fronteira] Limite logo acima de 1: 3 é primo e retorna [3], diferente da lista vazia de 1
    assert factorize(3) == [3]


def test_c19_r1():
    # [R1/normal] Entrada grande com fatores primos: 10**6 = 2^6*5^6
    assert factorize(1000000) == [2, 2, 2, 2, 2, 2, 5, 5, 5, 5, 5, 5]


def test_c20_r1():
    # [R1/normal] Ordem crescente com produto correto: 2*3*5*7*11 = 2310
    assert factorize(2310) == [2, 3, 5, 7, 11]


def test_c21_r1():
    # [R1/invalida] Entrada zero não possui fatoração em primos (não é inteiro positivo)
    with pytest.raises(ValueError):
        factorize(0)


def test_c22_r1():
    # [R1/invalida] Entrada negativa não possui fatoração em primos positivos
    with pytest.raises(ValueError):
        factorize(-12)


def test_c23_r1():
    # [R1/invalida] Entrada de tipo não inteiro (string) deve ser rejeitada
    with pytest.raises(TypeError):
        factorize('8')
