"""Testes gerados pela condição B2 (agente v2) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas ímpares positivos contam, pares ignorados (1^2 + 3^2 = 10)
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_c2_r1():
    # [R1/normal] Lista só com negativos e zero resulta em 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_c3_r1():
    # [R1/normal] Ímpar positivo somado a par negativo: apenas 9^2 = 81
    assert double_the_difference([9, -2]) == 81


def test_c4_r1():
    # [R1/normal] Lista com apenas zero retorna 0
    assert double_the_difference([0]) == 0


def test_c5_r1():
    # [R1/normal] Lista vazia retorna 0
    assert double_the_difference([]) == 0


def test_c6_r1():
    # [R1/normal] Único ímpar positivo 1 retorna 1^2 = 1
    assert double_the_difference([1]) == 1


def test_c7_r1():
    # [R1/normal] Único ímpar positivo 5 retorna 25
    assert double_the_difference([5]) == 25


def test_c8_r1():
    # [R1/normal] Somente pares positivos retornam 0
    assert double_the_difference([2, 4, 6, 8]) == 0


def test_c9_r1():
    # [R1/normal] Vários ímpares positivos: 1 + 9 + 25 + 49 = 84
    assert double_the_difference([1, 3, 5, 7]) == 84


def test_c10_r1():
    # [R1/normal] Ímpares negativos são ignorados mesmo sendo ímpares
    assert double_the_difference([-3, -5, 3]) == 9


def test_c11_r1():
    # [R1/normal] Mistura de ímpares positivos e negativos com pares: apenas positivos ímpares somam (1 + 25 = 26)
    assert double_the_difference([1, -3, 4, 5, -6, 0]) == 26


def test_c12_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado
    assert double_the_difference([7, 2, 3, 1]) == 59


def test_c13_r1():
    # [R1/normal] Números ímpares grandes são elevados ao quadrado corretamente (99^2 = 9801)
    assert double_the_difference([99]) == 9801


def test_c14_r1():
    # [R1/normal] Repetição de ímpares positivos conta cada ocorrência (3^2 + 3^2 = 18)
    assert double_the_difference([3, 3]) == 18


def test_c15_r1():
    # [R1/fronteira] Fronteira entre zero e um: 0 é ignorado, 1 é incluído
    assert double_the_difference([0, 1]) == 1


def test_c16_r1():
    # [R1/fronteira] Fronteira entre negativo e positivo: -1 é ignorado, 1 é incluído
    assert double_the_difference([-1, 1]) == 1


def test_c17_r1():
    # [R1/fronteira] Fronteira ímpar/par: 2 é ignorado, 3 é incluído
    assert double_the_difference([2, 3]) == 9


def test_c18_r1():
    # [R1/fronteira] Fronteira ímpar/par junto de negativo: -1 ignorado, 0 ignorado, 1 incluído
    assert double_the_difference([-1, 0, 1]) == 1


def test_c19_r1():
    # [R1/invalida] Números não inteiros (floats) são ignorados pela regra de descarte
    assert double_the_difference([1.5, 3.0, 2.5]) == 0


def test_c20_r1():
    # [R1/invalida] Float que é ímpar e positivo mas não inteiro deve ser ignorado; inteiro ímpar ao lado é contado
    assert double_the_difference([3.5, 3]) == 9


def test_c21_r1():
    # [R1/invalida] Strings na lista não são números inteiros e devem ser ignoradas
    assert double_the_difference(['a', '3', 3]) == 9


def test_c22_r1():
    # [R1/invalida] Valores booleanos não devem ser tratados como inteiros ímpares
    assert double_the_difference([True, False, 3]) == 9


def test_c23_r1():
    # [R1/invalida] Valor None na lista é ignorado
    assert double_the_difference([None, 3]) == 9
