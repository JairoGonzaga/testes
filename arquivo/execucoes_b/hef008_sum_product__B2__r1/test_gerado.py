"""Testes gerados pela condição B2 (agente v2) para hef008_sum_product."""

import math

import pytest

from alvo import sum_product


def test_c1_r1():
    # [R1/fronteira] Lista vazia: soma vazia é 0 e produto vazio é 1
    assert sum_product([]) == (0, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma e produto de [1, 2, 3, 4]
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento positivo: soma e produto são o próprio elemento
    assert sum_product([5]) == (5, 5)


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento zero: a soma é 0 e o produto é 0
    assert sum_product([0]) == (0, 0)


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    assert sum_product([-7]) == (-7, -7)


def test_c6_r1():
    # [R1/normal] Todos os elementos iguais a 1: soma igual ao tamanho e produto igual a 1
    assert sum_product([1, 1, 1]) == (3, 1)


def test_c7_r1():
    # [R1/normal] Lista com zero no meio: o produto deve ser 0 e a soma ignora o efeito multiplicativo
    assert sum_product([2, 0, 3]) == (5, 0)


def test_c8_r1():
    # [R1/normal] Números negativos apenas: soma negativa e produto com sinal conforme a quantidade de negativos (dois negativos resultam em positivo)
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_c9_r1():
    # [R1/normal] Dois negativos: produto positivo
    assert sum_product([-2, -3]) == (-5, 6)


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos
    assert sum_product([-4, 5, 2]) == (3, -40)


def test_c11_r1():
    # [R1/normal] Soma que resulta em zero com elementos não nulos
    assert sum_product([3, -3]) == (0, -9)


def test_c12_r1():
    # [R1/normal] Elementos repetidos
    assert sum_product([2, 2, 2]) == (6, 8)


def test_c13_r1():
    # [R1/normal] Lista com dois elementos positivos
    assert sum_product([10, 20]) == (30, 200)


def test_c14_r1():
    # [R1/normal] Ordem dos elementos não altera a soma nem o produto
    assert sum_product([4, 3, 2, 1]) == (10, 24)


def test_c15_r1():
    # [R1/normal] Valor grande: produto que excede o limite de inteiros de 64 bits, sem overflow em Python
    assert sum_product([1000000, 1000000, 1000000]) == (3000000, 10**18)


def test_c16_r1():
    # [R1/fronteira] Produto com fator 1 não altera o produto dos demais
    assert sum_product([1, 7, 9]) == (17, 63)


def test_c17_r1():
    # [R1/normal] Lista longa de inteiros pequenos
    assert sum_product([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == (55, 3628800)


def test_c18_r1():
    # [R1/normal] Lista com apenas um negativo e um positivo que se cancelam na soma
    assert sum_product([-100, 100]) == (0, -10000)


def test_c19_r1():
    # [R1/normal] Tipo de retorno é tupla (soma, produto) com a soma antes do produto
    assert sum_product([6, 7]) == (13, 42)


def test_c20_r1():
    # [R1/normal] Três negativos: produto negativo e soma negativa
    assert sum_product([-1, -1, -1]) == (-3, -1)
