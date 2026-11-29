"""Testes gerados pela condição B2 (agente v2) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos crescente retorna o último (maior) elemento
    assert max_element([1, 2, 3]) == 3


def test_c2_r1():
    # [R1/normal] Lista mista com negativos, repetidos e valor grande retorna o maior elemento (exemplo da docstring)
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_c3_r1():
    # [R1/normal] Maior elemento no início da lista
    assert max_element([10, 2, 7, 4]) == 10


def test_c4_r1():
    # [R1/normal] Maior elemento no meio da lista
    assert max_element([2, 9, 4, 1]) == 9


def test_c5_r1():
    # [R1/normal] Lista composta apenas por números negativos retorna o de maior valor (menos negativo)
    assert max_element([-5, -1, -10, -3]) == -1


def test_c6_r1():
    # [R1/normal] Lista em ordem decrescente retorna o primeiro elemento
    assert max_element([9, 7, 5, 3, 1]) == 9


def test_c7_r1():
    # [R1/normal] Lista com números de ponto flutuante retorna o maior valor
    assert max_element([1.5, 0.2, 3.75, -2.0]) == pytest.approx(3.75)


def test_c8_r1():
    # [R1/normal] Lista com elementos de valor máximo repetido retorna esse valor
    assert max_element([4, 8, 8, 2]) == 8


def test_c9_r1():
    # [R1/normal] Lista com números grandes retorna o maior
    assert max_element([1000000, 999999, 1000001]) == 1000001


def test_c10_r1():
    # [R1/normal] Lista com zero e valores positivos e negativos retorna o maior positivo
    assert max_element([0, -4, 6, -8, 0]) == 6


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento retorna esse próprio elemento
    assert max_element([42]) == 42


def test_c12_r1():
    # [R1/fronteira] Lista com um único elemento negativo retorna esse elemento
    assert max_element([-7]) == -7


def test_c13_r1():
    # [R1/fronteira] Lista com todos os elementos iguais retorna esse valor
    assert max_element([3, 3, 3, 3]) == 3


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos retorna o maior, independentemente da posição
    assert max_element([2, 5]) == 5


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos, maior na primeira posição
    assert max_element([5, 2]) == 5


def test_c16_r1():
    # [R1/fronteira] Lista com menor inteiro possível em relação a valores positivos retorna o maior, mesmo que haja valores muito negativos
    assert max_element([-10**30, 1, -1]) == 1


def test_c17_r1():
    # [R1/fronteira] Lista com infinito positivo retorna infinito
    assert max_element([1, float('inf'), 5]) == float('inf')


def test_c18_r1():
    # [R1/fronteira] Lista com infinito negativo e valores finitos retorna o maior finito
    assert max_element([float('-inf'), -2, -9]) == -2


def test_c19_r1():
    # [R1/fronteira] Lista com inteiros muito grandes (acima de 2**53) retorna o maior exato
    assert max_element([10**20, 10**20 + 1, 5]) == 10**20 + 1


def test_c20_r1():
    # [R1/invalida] Lista vazia não possui elemento máximo, deve levantar exceção
    with pytest.raises(ValueError):
        max_element([])
