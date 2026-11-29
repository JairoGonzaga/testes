"""Testes gerados pela condição B2 (agente v2) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos quadrados dos ímpares em [1,3,2,0] = 1+9 = 10
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: apenas negativos e pares, resultado 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: ímpar positivo 9 ao quadrado e negativo -2 ignorado, resultado 81
    assert double_the_difference([9, -2]) == 81


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: lista com apenas zero resulta em 0
    assert double_the_difference([0]) == 0


def test_c5_r1():
    # [R1/normal] Lista vazia deve retornar 0
    assert double_the_difference([]) == 0


def test_c6_r1():
    # [R1/normal] Único ímpar positivo 5 gera 25
    assert double_the_difference([5]) == 25


def test_c7_r1():
    # [R1/normal] Todos ímpares positivos [1,3,5]: 1+9+25 = 35
    assert double_the_difference([1, 3, 5]) == 35


def test_c8_r1():
    # [R1/normal] Apenas pares positivos devem ser ignorados, resultado 0
    assert double_the_difference([2, 4, 6, 8]) == 0


def test_c9_r1():
    # [R1/normal] Apenas ímpares negativos devem ser ignorados, resultado 0
    assert double_the_difference([-1, -3, -5]) == 0


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos: só positivos ímpares contam: 3^2 + 7^2 = 58
    assert double_the_difference([3, -7, 7, -3, 4]) == 58


def test_c11_r1():
    # [R1/normal] Ímpar grande: 99^2 = 9801
    assert double_the_difference([99]) == 9801


def test_c12_r1():
    # [R1/normal] Repetição de ímpares conta cada ocorrência: 1+1+1 = 3
    assert double_the_difference([1, 1, 1]) == 3


def test_c13_r1():
    # [R1/fronteira] Limite inferior de ímpar positivo: 1 gera 1
    assert double_the_difference([1]) == 1


def test_c14_r1():
    # [R1/fronteira] Fronteira entre zero e positivo: 0 é ignorado, 1 conta: resultado 1
    assert double_the_difference([0, 1]) == 1


def test_c15_r1():
    # [R1/fronteira] Fronteira entre negativo e zero: -1 é ignorado, 0 não contribui: resultado 0
    assert double_the_difference([-1, 0]) == 0


def test_c16_r1():
    # [R1/fronteira] Fronteira par/ímpar: 2 ignorado, 3 conta: resultado 9
    assert double_the_difference([2, 3]) == 9


def test_c17_r1():
    # [R1/invalida] Valores não inteiros (floats) devem ser ignorados: 1.5 e 3.0 não contam, resultado 0
    assert double_the_difference([1.5, 3.0]) == 0


def test_c18_r1():
    # [R1/invalida] Float ímpar-equivalente é ignorado, mas inteiro ímpar ao lado conta: [2.5, 5] resulta em 25
    assert double_the_difference([2.5, 5]) == 25


def test_c19_r1():
    # [R1/invalida] Strings não são números inteiros e devem ser ignoradas: resultado 0
    assert double_the_difference(['1', '3']) == 0


def test_c20_r1():
    # [R1/invalida] Booleanos não são inteiros considerados válidos: True e False não devem contar, resultado 0
    assert double_the_difference([True, False]) == 0


def test_c21_r1():
    # [R1/invalida] Mistura de tipos válidos e inválidos: apenas o inteiro ímpar 3 conta, resultado 9
    assert double_the_difference(['a', 3, 2.0, None, -1]) == 9


def test_c22_r1():
    # [R1/normal] Ímpar grande com o padrão da soma: 1001 gera 1002001 (validação de inteiro grande)
    assert double_the_difference([1001]) == 1002001
