"""Testes gerados pela condição B2 (agente v2) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista com inteiros positivos crescentes; retorna o maior, que é o último elemento
    assert max_element([1, 2, 3]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com negativos, repetidos e valor máximo no meio da lista
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_c3_r1():
    # [R1/normal] Lista com inteiros em ordem decrescente; o máximo é o primeiro elemento
    assert max_element([9, 7, 4, 2, 1]) == 9


def test_c4_r1():
    # [R1/normal] Lista com todos os elementos negativos; retorna o de maior valor (menos negativo)
    assert max_element([-10, -3, -7, -1, -8]) == -1


def test_c5_r1():
    # [R1/normal] Lista mista de negativos e positivos, máximo positivo no início
    assert max_element([4, -2, -9, 0, -1]) == 4


def test_c6_r1():
    # [R1/normal] Lista com valores repetidos do máximo; retorna o valor máximo
    assert max_element([2, 8, 8, 5, 8]) == 8


def test_c7_r1():
    # [R1/normal] Lista com números de ponto flutuante; retorna o maior float
    assert max_element([1.5, 3.25, -0.5, 2.75]) == pytest.approx(3.25)


def test_c8_r1():
    # [R1/normal] Lista mista de int e float; compara valores numericamente e retorna o maior
    assert max_element([1, 2.5, 2, 0.75]) == pytest.approx(2.5)


def test_c9_r1():
    # [R1/normal] Lista com strings; retorna a string de maior ordem lexicográfica
    assert max_element(['apple', 'banana', 'cherry']) == 'cherry'


def test_c10_r1():
    # [R1/normal] Lista com um único elemento; o máximo é o próprio elemento
    assert max_element([42]) == 42


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento zero
    assert max_element([0]) == 0


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos iguais; retorna o valor comum
    assert max_element([7, 7]) == 7


def test_c13_r1():
    # [R1/fronteira] Lista com dois elementos distintos, maior no segundo índice
    assert max_element([3, 10]) == 10


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos distintos, maior no primeiro índice
    assert max_element([10, 3]) == 10


def test_c15_r1():
    # [R1/fronteira] Lista com valores negativos e zero; o zero é o máximo
    assert max_element([-5, -2, 0, -9]) == 0


def test_c16_r1():
    # [R1/fronteira] Lista de inteiros muito grandes, dentro da faixa de int
    assert max_element([10**30, 10**29, 5]) == 10**30


def test_c17_r1():
    # [R1/fronteira] Lista contendo infinito positivo; o máximo é infinito
    assert max_element([1, float('inf'), 100]) == float('inf')


def test_c18_r1():
    # [R1/fronteira] Lista contendo infinito negativo com demais valores finitos; o máximo é o maior finito
    assert max_element([float('-inf'), -4, -8]) == -4


def test_c19_r1():
    # [R1/normal] Lista com elementos de tipos iguais e valores grandes em posições variadas
    assert max_element([100, 2000, 300, 20000, 3]) == 20000


def test_c20_r1():
    # [R1/normal] Lista de tamanho maior com máximo no final, verificando varredura completa
    assert max_element([1, 4, 2, 8, 6, 3, 5, 7, 0, 9]) == 9


def test_c21_r1():
    # [R1/normal] Lista de floats negativos com máximo próximo de zero
    assert max_element([-0.001, -0.5, -10.0]) == pytest.approx(-0.001)
