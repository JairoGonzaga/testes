"""Testes gerados pela condição B2 (agente v2) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] Lista de tamanho ímpar com inteiros desordenados; mediana é o elemento central após ordenar
    assert median([3, 1, 2, 4, 5]) == 3


def test_c2_r1():
    # [R1/normal] Lista de tamanho par; mediana é a média dos dois elementos centrais, com resultado float
    assert median([-10, 4, 6, 1000, 10, 20]) == pytest.approx(15.0)


def test_c3_r1():
    # [R1/normal] Lista com um único elemento; a mediana é o próprio elemento
    assert median([7]) == 7


def test_c4_r1():
    # [R1/normal] Lista de dois elementos; mediana é a média dos dois
    assert median([1, 2]) == pytest.approx(1.5)


def test_c5_r1():
    # [R1/normal] Lista já ordenada de tamanho ímpar
    assert median([1, 2, 3, 4, 5]) == 3


def test_c6_r1():
    # [R1/normal] Lista ordenada em ordem decrescente de tamanho ímpar
    assert median([9, 7, 5, 3, 1]) == 5


def test_c7_r1():
    # [R1/normal] Lista ordenada em ordem decrescente de tamanho par
    assert median([8, 6, 4, 2]) == pytest.approx(5.0)


def test_c8_r1():
    # [R1/normal] Lista com todos os elementos iguais; mediana é esse valor
    assert median([5, 5, 5, 5]) == pytest.approx(5.0)


def test_c9_r1():
    # [R1/normal] Lista com elementos repetidos de tamanho ímpar
    assert median([1, 2, 2, 3, 3]) == 2


def test_c10_r1():
    # [R1/normal] Lista somente com valores negativos de tamanho ímpar
    assert median([-5, -1, -3]) == -3


def test_c11_r1():
    # [R1/normal] Lista com valores negativos e positivos de tamanho par
    assert median([-4, -2, 2, 4]) == pytest.approx(0.0)


def test_c12_r1():
    # [R1/normal] Lista com valores decimais de tamanho ímpar
    assert median([0.5, 2.5, 1.5]) == pytest.approx(1.5)


def test_c13_r1():
    # [R1/normal] Lista com valores decimais de tamanho par; média dos centrais
    assert median([1.0, 2.0, 3.0, 4.0]) == pytest.approx(2.5)


def test_c14_r1():
    # [R1/normal] Lista com outlier grande de tamanho ímpar; mediana não é afetada pelo valor extremo
    assert median([1, 2, 3, 1000000]) == pytest.approx(2.5)


def test_c15_r1():
    # [R1/normal] Lista com valor zero de tamanho ímpar
    assert median([0, 10, -10]) == 0


def test_c16_r1():
    # [R1/fronteira] Limite inferior do tamanho par: exatamente dois elementos com valores negativos
    assert median([-3, -7]) == pytest.approx(-5.0)


def test_c17_r1():
    # [R1/fronteira] Limite inferior do tamanho ímpar: três elementos, mediana no meio
    assert median([10, 30, 20]) == 20


def test_c18_r1():
    # [R1/fronteira] Elementos centrais iguais em lista de tamanho par
    assert median([1, 4, 4, 9]) == pytest.approx(4.0)


def test_c19_r1():
    # [R1/fronteira] Valores muito grandes que excedem float de precisão, tamanho ímpar
    assert median([10**30, 10**30 + 1, 10**30 + 2]) == 10**30 + 1


def test_c20_r1():
    # [R1/invalida] Lista vazia não possui mediana definida pelas regras
    with pytest.raises(Exception):
        median([])
