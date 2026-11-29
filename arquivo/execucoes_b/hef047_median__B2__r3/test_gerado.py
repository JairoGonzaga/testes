"""Testes gerados pela condição B2 (agente v2) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] Lista ímpar desordenada: mediana é o elemento central após ordenação
    assert median([3, 1, 2, 4, 5]) == 3


def test_c2_r1():
    # [R1/normal] Lista par desordenada com valores negativos e grande outlier: média dos dois centrais (6 e 10)
    assert median([-10, 4, 6, 1000, 10, 20]) == pytest.approx(8.0)


def test_c3_r1():
    # [R1/normal] Lista par com elementos centrais 6 e 10 e dois outliers, verificando o caso da docstring
    assert median([-10, 4, 6, 1000, 10, 20]) == pytest.approx(8.0)


def test_c4_r1():
    # [R1/normal] Lista com um único elemento: a mediana é o próprio elemento
    assert median([7]) == 7


def test_c5_r1():
    # [R1/normal] Lista de dois elementos: média aritmética dos dois
    assert median([1, 2]) == pytest.approx(1.5)


def test_c6_r1():
    # [R1/normal] Lista já ordenada de tamanho ímpar
    assert median([1, 2, 3, 4, 5, 6, 7]) == 4


def test_c7_r1():
    # [R1/normal] Lista ordenada decrescente de tamanho ímpar
    assert median([9, 7, 5, 3, 1]) == 5


def test_c8_r1():
    # [R1/normal] Lista ordenada decrescente de tamanho par
    assert median([10, 8, 6, 4]) == pytest.approx(7.0)


def test_c9_r1():
    # [R1/normal] Lista com todos os elementos iguais: mediana é esse valor
    assert median([5, 5, 5, 5]) == pytest.approx(5.0)


def test_c10_r1():
    # [R1/normal] Lista de tamanho ímpar com todos os elementos iguais
    assert median([2, 2, 2]) == 2


def test_c11_r1():
    # [R1/normal] Lista com apenas valores negativos de tamanho ímpar
    assert median([-5, -1, -3]) == -3


def test_c12_r1():
    # [R1/normal] Lista com apenas valores negativos de tamanho par
    assert median([-4, -2, -8, -6]) == pytest.approx(-5.0)


def test_c13_r1():
    # [R1/normal] Lista com valores repetidos, tamanho ímpar
    assert median([1, 2, 2, 3, 3, 3, 4]) == 3


def test_c14_r1():
    # [R1/normal] Lista com valores repetidos, tamanho par, mediana cai entre dois valores distintos
    assert median([1, 1, 2, 3]) == pytest.approx(1.5)


def test_c15_r1():
    # [R1/normal] Lista com números de ponto flutuante, tamanho ímpar
    assert median([0.5, 2.5, 1.5]) == pytest.approx(1.5)


def test_c16_r1():
    # [R1/normal] Lista com números de ponto flutuante, tamanho par
    assert median([1.0, 2.0, 3.0, 4.0]) == pytest.approx(2.5)


def test_c17_r1():
    # [R1/normal] Lista com mistura de negativos e positivos, tamanho ímpar
    assert median([-3, 0, 3, -1, 1]) == 0


def test_c18_r1():
    # [R1/normal] Mediana de lista par que inclui zero entre os elementos centrais
    assert median([0, -2, 4, 2]) == pytest.approx(1.0)


def test_c19_r1():
    # [R1/fronteira] Duas posições com mesmo valor no meio: mediana permanece inalterada
    assert median([10, 20, 20, 30]) == pytest.approx(20.0)


def test_c20_r1():
    # [R1/fronteira] Lista ímpar de tamanho 3 com menor e maior valores nas extremidades
    assert median([100, 50, -100]) == 50


def test_c21_r1():
    # [R1/fronteira] Lista par de tamanho 2 com valores idênticos
    assert median([4, 4]) == pytest.approx(4.0)


def test_c22_r1():
    # [R1/fronteira] Lista com valores grandes, verificando que a mediana não sofre overflow
    assert median([10**30, 10**30 + 2]) == 10**30 + 1


def test_c23_r1():
    # [R1/invalida] Lista vazia não tem mediana definida pelas regras; deve levantar exceção
    with pytest.raises(ValueError):
        median([])
