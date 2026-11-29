"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: positivos, negativo e zero ausente, produto de sinais negativo
    r = prod_signs([1, 2, 2, -4])
    assert type(r).__name__ == 'int'
    assert r == -9


def test_c2_r1():
    # [R1/normal] Exemplo da docstring contendo zero: resultado deve ser 0 pelo produto de sinais
    r = prod_signs([0, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/fronteira] Lista vazia retorna None
    r = prod_signs([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c4_r1():
    # [R1/normal] Único elemento positivo
    r = prod_signs([5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c5_r1():
    # [R1/normal] Único elemento negativo: produto de sinais -1
    r = prod_signs([-5])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c6_r1():
    # [R1/fronteira] Único elemento zero: magnitude 0
    r = prod_signs([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Dois negativos: produto de sinais positivo
    r = prod_signs([-1, -2])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Três negativos: produto de sinais negativo
    r = prod_signs([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c9_r1():
    # [R1/normal] Todos positivos com magnitudes variadas
    r = prod_signs([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos com número par de negativos
    r = prod_signs([3, -1, 2, -2])
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c11_r1():
    # [R1/fronteira] Zero no meio da lista anula o produto de sinais
    r = prod_signs([2, 0, -3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Vários zeros: magnitudes nulas e produto zero
    r = prod_signs([0, 0, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Zero com negativos: sinal zero ainda anula a soma
    r = prod_signs([-2, 0, -2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] Magnitude 1 com sinais alternados, número ímpar de negativos
    r = prod_signs([1, -1, 1])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c15_r1():
    # [R1/normal] Magnitude 1 com dois negativos
    r = prod_signs([-1, -1, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/normal] Números maiores com número ímpar de negativos
    r = prod_signs([10, -20, 30])
    assert type(r).__name__ == 'int'
    assert r == -60


def test_c17_r1():
    # [R1/normal] Números com magnitudes iguais e sinais opostos
    r = prod_signs([7, -7])
    assert type(r).__name__ == 'int'
    assert r == -14


def test_c18_r1():
    # [R1/normal] Lista com um negativo entre muitos positivos
    r = prod_signs([4, 5, -6, 7])
    assert type(r).__name__ == 'int'
    assert r == -22


def test_c19_r1():
    # [R1/fronteira] Negativos em posições extremas da lista
    r = prod_signs([-1, 2, 3, -4])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c20_r1():
    # [R1/normal] Lista com quatro negativos e um positivo
    r = prod_signs([-1, -2, -3, -4, 5])
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c21_r1():
    # [R1/normal] Lista de tamanho moderado com sinais mistos
    r = prod_signs([2, -3, 0, 4, -5, 6])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/fronteira] Lista com apenas zeros
    r = prod_signs([0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/normal] Lista com apenas negativos, quantidade par
    r = prod_signs([-3, -6, -9, -12])
    assert type(r).__name__ == 'int'
    assert r == 30


def test_c24_r1():
    # [R1/normal] Lista com apenas negativos, quantidade ímpar
    r = prod_signs([-3, -6, -9])
    assert type(r).__name__ == 'int'
    assert r == -18
