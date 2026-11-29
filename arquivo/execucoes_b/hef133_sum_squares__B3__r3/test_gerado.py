"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de inteiros positivos [1,2,3], esperado 14
    r = sum_squares([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: [1,4,9], esperado 98
    r = sum_squares([1, 4, 9])
    assert type(r).__name__ == 'int'
    assert r == 98


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: [1,3,5,7], esperado 84
    r = sum_squares([1, 3, 5, 7])
    assert type(r).__name__ == 'int'
    assert r == 84


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com decimais positivos que arredondam para cima: [1.4,4.2,0], esperado 29
    r = sum_squares([1.4, 4.2, 0])
    assert type(r).__name__ == 'int'
    assert r == 29


def test_c5_r1():
    # [R1/normal] Exemplo da docstring com decimal negativo: [-2.4,1,1], esperado 6
    r = sum_squares([-2.4, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c6_r1():
    # [R1/fronteira] Lista vazia: soma de nenhum quadrado deve ser 0
    r = sum_squares([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento inteiro zero
    r = sum_squares([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] Valor decimal pequeno positivo 0.1 deve arredondar para 1 (ceiling), resultando em 1
    r = sum_squares([0.1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/fronteira] Inteiro exato 2 não deve ser arredondado para cima, resultando em 4
    r = sum_squares([2])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c10_r1():
    # [R1/fronteira] Valor 2.0000001 deve arredondar para 3 (ceiling), resultando em 9
    r = sum_squares([2.0000001])
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c11_r1():
    # [R1/fronteira] Valor -0.5 arredonda para cima (ceiling) para 0, resultando em 0
    r = sum_squares([-0.5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Valor -1.0 exato, sem arredondamento, resultando em 1
    r = sum_squares([-1.0])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Valor -1.5 arredonda para cima (ceiling) para -1, resultando em 1
    r = sum_squares([-1.5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/normal] Lista com apenas negativos inteiros [-1,-2,-3], soma dos quadrados 14
    r = sum_squares([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c15_r1():
    # [R1/normal] Lista com elementos repetidos [2,2,2], esperado 12
    r = sum_squares([2, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c16_r1():
    # [R1/normal] Lista com apenas zeros [0,0], esperado 0
    r = sum_squares([0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Mistura de positivos, negativos e decimais [0.5,-0.5,1.2], arredondados para [1,0,2], esperado 5
    r = sum_squares([0.5, -0.5, 1.2])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c18_r1():
    # [R1/normal] Lista de tamanho maior com inteiros pequenos [1,2,3,4,5], esperado 55
    r = sum_squares([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c19_r1():
    # [R1/normal] Elemento único decimal positivo grande em relação à casa unitária [3.7], arredonda para 4, esperado 16
    r = sum_squares([3.7])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c20_r1():
    # [R1/normal] Lista de inteiros de sinais alternados [-3,3], esperado 18
    r = sum_squares([-3, 3])
    assert type(r).__name__ == 'int'
    assert r == 18
