"""Testes gerados pela condição B2 (agente v2) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de inteiros ímpar, mediana é o elemento central após ordenar
    assert median([3, 1, 2, 4, 5]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista par, mediana é a média dos dois centrais, com valores negativos e outlier
    assert median([-10, 4, 6, 1000, 10, 20]) == pytest.approx(15.0)


def test_c3_r1():
    # [R1/normal] Lista com um único elemento: mediana é o próprio elemento
    assert median([7]) == 7


def test_c4_r1():
    # [R1/normal] Lista de dois elementos: mediana é a média dos dois
    assert median([1, 2]) == pytest.approx(1.5)


def test_c5_r1():
    # [R1/normal] Lista de dois elementos em ordem decrescente: a ordenação deve ocorrer antes de calcular
    assert median([10, 4]) == pytest.approx(7.0)


def test_c6_r1():
    # [R1/normal] Lista ímpar já ordenada crescente
    assert median([1, 2, 3, 4, 5, 6, 7]) == 4


def test_c7_r1():
    # [R1/normal] Lista ímpar ordenada decrescente
    assert median([9, 7, 5, 3, 1]) == 5


def test_c8_r1():
    # [R1/normal] Lista par com números em ordem arbitrária
    assert median([8, 2, 6, 4]) == pytest.approx(5.0)


def test_c9_r1():
    # [R1/normal] Lista com valores repetidos (ímpar)
    assert median([5, 5, 5, 1, 9]) == 5


def test_c10_r1():
    # [R1/normal] Lista com todos os elementos iguais (par)
    assert median([4, 4, 4, 4]) == pytest.approx(4.0)


def test_c11_r1():
    # [R1/normal] Lista somente com valores negativos (ímpar)
    assert median([-5, -1, -3]) == -3


def test_c12_r1():
    # [R1/normal] Lista com negativos e positivos, número par de elementos, mediana cruza zero
    assert median([-3, -1, 1, 3]) == pytest.approx(0.0)


def test_c13_r1():
    # [R1/normal] Lista com valores float ímpar
    assert median([1.5, 0.5, 2.5]) == pytest.approx(1.5)


def test_c14_r1():
    # [R1/normal] Lista com floats de média par
    assert median([0.5, 1.5, 2.5, 3.5]) == pytest.approx(2.0)


def test_c15_r1():
    # [R1/normal] Lista com um outlier grande: mediana não é afetada pelo valor extremo
    assert median([1, 2, 3, 1000000]) == pytest.approx(2.5)


def test_c16_r1():
    # [R1/normal] Lista com elementos de tamanho significativo ímpar, ordem embaralhada
    assert median([10, 30, 20, 50, 40, 60, 0]) == 30


def test_c17_r1():
    # [R1/fronteira] Limite inferior de tamanho: lista de um elemento negativo
    assert median([-42]) == -42


def test_c18_r1():
    # [R1/fronteira] Limite do menor par: dois elementos com diferença mínima
    assert median([100, 101]) == pytest.approx(100.5)


def test_c19_r1():
    # [R1/fronteira] Limite ímpar vs par: três elementos (ímpar) versus adição de um elemento tornando par, mesma sequência
    assert median([1, 2, 3, 4]) == pytest.approx(2.5)


def test_c20_r1():
    # [R1/fronteira] Valores grandes que não causam overflow na média de dois centrais
    assert median([10**30, 10**30 + 2]) == 10**30 + 1


def test_c21_r1():
    # [R1/normal] Tupla de entrada não é lista; mas a mediana de uma lista com valores inteiros grandes ímpar
    assert median([1000, 2000, 3000]) == 2000


def test_c22_r1():
    # [R1/normal] Lista par com elementos de sinais mistos, média resulta em valor fracionário
    assert median([-7, 2, 5, 10]) == pytest.approx(3.5)
