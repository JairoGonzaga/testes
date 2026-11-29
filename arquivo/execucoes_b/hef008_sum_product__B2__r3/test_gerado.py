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
    # [R1/fronteira] Lista com um único elemento zero: soma 0 e produto 0
    assert sum_product([0]) == (0, 0)


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    assert sum_product([-7]) == (-7, -7)


def test_c6_r1():
    # [R1/normal] Lista somente com zeros: soma 0 e produto 0
    assert sum_product([0, 0, 0]) == (0, 0)


def test_c7_r1():
    # [R1/normal] Zero em meio a outros valores zera o produto mas não a soma
    assert sum_product([3, 0, 4]) == (7, 0)


def test_c8_r1():
    # [R1/normal] Lista somente com negativos: soma negativa e produto com sinal conforme a quantidade de fatores
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_c9_r1():
    # [R1/normal] Dois negativos resultam em produto positivo
    assert sum_product([-2, -3]) == (-5, 6)


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos
    assert sum_product([-2, 3, 4]) == (5, -24)


def test_c11_r1():
    # [R1/normal] Soma e produto se cancelam em valores opostos
    assert sum_product([5, -5]) == (0, -25)


def test_c12_r1():
    # [R1/normal] Elementos iguais repetidos
    assert sum_product([2, 2, 2]) == (6, 8)


def test_c13_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado
    assert sum_product([4, 3, 2, 1]) == (10, 24)


def test_c14_r1():
    # [R1/normal] Elemento 1 é neutro no produto
    assert sum_product([1, 1, 1]) == (3, 1)


def test_c15_r1():
    # [R1/normal] Lista com um 1 e outro valor: produto igual ao outro valor
    assert sum_product([1, 9]) == (10, 9)


def test_c16_r1():
    # [R1/normal] Valores grandes que excedem 32 bits sem overflow
    assert sum_product([100000, 100000]) == (200000, 10000000000)


def test_c17_r1():
    # [R1/fronteira] Produto que ultrapassa 64 bits mantém precisão inteira arbitrária
    assert sum_product([10**10, 10**10, 10**10]) == (3*10**10, 10**30)


def test_c18_r1():
    # [R1/normal] Sequência de 1 a 10
    assert sum_product([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == (55, 3628800)


def test_c19_r1():
    # [R1/normal] Lista com dois elementos positivos
    assert sum_product([6, 7]) == (13, 42)


def test_c20_r1():
    # [R1/normal] Lista com um zero e um negativo
    assert sum_product([0, -4]) == (-4, 0)


def test_c21_r1():
    # [R1/fronteira] Lista vazia passada como argumento nomeado
    assert sum_product(numbers=[]) == (0, 1)
