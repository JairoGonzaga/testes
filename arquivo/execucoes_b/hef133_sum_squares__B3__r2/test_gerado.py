"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: inteiros positivos [1,2,3] -> 14
    r = sum_squares([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: inteiros [1,4,9] -> 98
    r = sum_squares([1, 4, 9])
    assert type(r).__name__ == 'int'
    assert r == 98


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: [1,3,5,7] -> 84
    r = sum_squares([1, 3, 5, 7])
    assert type(r).__name__ == 'int'
    assert r == 84


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com decimais positivos e zero: [1.4,4.2,0] -> 29
    r = sum_squares([1.4, 4.2, 0])
    assert type(r).__name__ == 'int'
    assert r == 29


def test_c5_r1():
    # [R1/normal] Exemplo da docstring com negativo decimal: [-2.4,1,1] -> 6
    r = sum_squares([-2.4, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c6_r1():
    # [R1/fronteira] Lista vazia: soma de nenhum elemento deve ser zero
    r = sum_squares([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento inteiro
    r = sum_squares([5])
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c8_r1():
    # [R1/fronteira] Lista com um único decimal positivo logo acima de 0 (arredonda para cima para 1)
    r = sum_squares([0.1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/fronteira] Decimal exatamente inteiro (2.0) não deve ser arredondado além do próprio valor
    r = sum_squares([2.0])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c10_r1():
    # [R1/fronteira] Decimal negativo próximo de zero (-0.1 arredonda para cima para 0)
    r = sum_squares([-0.1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] Decimal negativo logo abaixo de -1 (-1.1 arredonda para cima para -1)
    r = sum_squares([-1.1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Valor decimal 1.0 e 1.000001 (ceiling sobe para 2 no segundo caso)
    r = sum_squares([1.0, 1.000001])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c13_r1():
    # [R1/normal] Somente zeros: todos os quadrados são zero
    r = sum_squares([0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] Somente negativos inteiros: quadrado elimina o sinal
    r = sum_squares([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c15_r1():
    # [R1/normal] Mistura de positivos e negativos inteiros
    r = sum_squares([-3, 3, 2])
    assert type(r).__name__ == 'int'
    assert r == 22


def test_c16_r1():
    # [R1/normal] Lista com repetição de valores
    r = sum_squares([2, 2, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c17_r1():
    # [R1/normal] Lista com zero e decimais negativos e positivos
    r = sum_squares([0, -0.5, 0.5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] Ordem dos elementos não deve alterar o resultado (comparar com C1 em ordem invertida)
    r = sum_squares([3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 14


def test_c19_r1():
    # [R1/normal] Lista mais longa com inteiros pequenos
    r = sum_squares([1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c20_r1():
    # [R1/normal] Decimais que arredondam para cima de forma diferente do arredondamento comum: [1.5, 2.5]
    r = sum_squares([1.5, 2.5])
    assert type(r).__name__ == 'int'
    assert r == 13
