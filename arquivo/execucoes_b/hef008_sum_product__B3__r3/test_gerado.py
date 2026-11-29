"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef008_sum_product."""

import math

import pytest

from alvo import sum_product


def test_c1_r1():
    # [R1/fronteira] lista vazia: soma deve ser 0 e produto 1 (elemento neutro de cada operação)
    r = sum_product([])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c2_r1():
    # [R1/normal] exemplo da docstring com inteiros positivos consecutivos
    r = sum_product([1, 2, 3, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 24)


def test_c3_r1():
    # [R1/fronteira] lista com um único elemento: soma e produto são o próprio elemento
    r = sum_product([5])
    assert type(r).__name__ == 'tuple'
    assert r == (5, 5)


def test_c4_r1():
    # [R1/fronteira] lista com um único elemento zero: soma 0 e produto 0
    r = sum_product([0])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c5_r1():
    # [R1/fronteira] lista com um único elemento negativo
    r = sum_product([-3])
    assert type(r).__name__ == 'tuple'
    assert r == (-3, -3)


def test_c6_r1():
    # [R1/fronteira] lista contendo zero: produto deve ser 0 independentemente dos demais elementos
    r = sum_product([2, 0, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (9, 0)


def test_c7_r1():
    # [R1/normal] lista só com negativos: soma negativa e produto com sinal conforme a paridade da quantidade
    r = sum_product([-1, -2, -3])
    assert type(r).__name__ == 'tuple'
    assert r == (-6, -6)


def test_c8_r1():
    # [R1/normal] mistura de positivos e negativos com soma e produto negativos
    r = sum_product([2, -3, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (3, -24)


def test_c9_r1():
    # [R1/normal] dois negativos produzem produto positivo
    r = sum_product([-2, -5])
    assert type(r).__name__ == 'tuple'
    assert r == (-7, 10)


def test_c10_r1():
    # [R1/normal] soma e produto se cancelando em valores opostos
    r = sum_product([3, -3])
    assert type(r).__name__ == 'tuple'
    assert r == (0, -9)


def test_c11_r1():
    # [R1/normal] todos os elementos iguais a 1: produto 1 e soma igual ao tamanho
    r = sum_product([1, 1, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (3, 1)


def test_c12_r1():
    # [R1/normal] elementos repetidos sem zero
    r = sum_product([2, 2, 2])
    assert type(r).__name__ == 'tuple'
    assert r == (6, 8)


def test_c13_r1():
    # [R1/fronteira] lista com dois elementos, o menor caso não trivial
    r = sum_product([4, 6])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 24)


def test_c14_r1():
    # [R1/normal] ordem dos elementos não altera a soma nem o produto
    r = sum_product([4, 1, 3])
    assert type(r).__name__ == 'tuple'
    assert r == (8, 12)


def test_c15_r1():
    # [R1/normal] produto de um fator 1 não altera o resultado dos demais
    r = sum_product([1, 9])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 9)


def test_c16_r1():
    # [R1/normal] lista com muitos elementos pequenos para checar acumulação
    r = sum_product([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'tuple'
    assert r == (21, 720)


def test_c17_r1():
    # [R1/normal] lista com zeros e negativo: produto nulo e soma negativa
    r = sum_product([0, -4, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (-4, 0)


def test_c18_r1():
    # [R1/normal] valores maiores para verificar produto que cresce rapidamente
    r = sum_product([10, 10, 10])
    assert type(r).__name__ == 'tuple'
    assert r == (30, 1000)


def test_c19_r1():
    # [R1/normal] soma zero com elementos não nulos e produto não nulo
    r = sum_product([1, -1, 2, -2])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 4)


def test_c20_r1():
    # [R1/normal] exemplo com dois negativos e um positivo
    r = sum_product([-1, 4, -2])
    assert type(r).__name__ == 'tuple'
    assert r == (1, 8)


def test_c21_r1():
    # [R1/fronteira] lista com um único elemento grande, para verificar retorno sem alteração
    r = sum_product([100])
    assert type(r).__name__ == 'tuple'
    assert r == (100, 100)


def test_c22_r1():
    # [R1/normal] combinação de 1 e -1 que gera produto -1
    r = sum_product([1, -1, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (1, -1)
