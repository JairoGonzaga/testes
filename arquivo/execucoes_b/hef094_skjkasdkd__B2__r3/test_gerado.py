"""Testes gerados pela condição B2 (agente v2) para hef094_skjkasdkd."""

import math

import pytest

from alvo import skjkasdkd


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: maior primo é 181, soma dos dígitos 10
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: maior primo é 4597, soma dos dígitos 25
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: maior primo é 5107, soma dos dígitos 13
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13


def test_c4_r1():
    # [R1/normal] Exemplo 4 da docstring: maior primo é 99? não — maior primo é 83, soma dos dígitos 11
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11


def test_c5_r1():
    # [R1/normal] Exemplo 5 da docstring: único primo relevante é 3, soma dos dígitos 3
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3


def test_c6_r1():
    # [R1/normal] Exemplo 6 da docstring: maior primo é 7, soma dos dígitos 7
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento primo
    assert skjkasdkd([2]) == 2


def test_c8_r1():
    # [R1/fronteira] Lista com um único primo de dois dígitos: soma dos dígitos de 97 é 16
    assert skjkasdkd([97]) == 16


def test_c9_r1():
    # [R1/fronteira] Menor primo possível (2) entre não-primos; soma dos dígitos 2
    assert skjkasdkd([0, 1, 4, 6, 8, 9, 2]) == 2


def test_c10_r1():
    # [R1/fronteira] Número 1 não é primo; lista só com 1 e 0 não tem primos
    with pytest.raises(ValueError):
        skjkasdkd([0, 1, 1, 0])


def test_c11_r1():
    # [R1/normal] Maior primo aparece em posição final; valida que não é o primeiro encontrado
    assert skjkasdkd([2, 3, 5, 7, 11]) == 2


def test_c12_r1():
    # [R1/normal] Maior primo (11) não está no início: resposta soma dígitos de 11 = 2
    assert skjkasdkd([2, 3, 5, 7, 11]) == 2


def test_c13_r1():
    # [R1/normal] Primos repetidos: maior primo 13, soma dos dígitos 4
    assert skjkasdkd([13, 13, 5, 5, 2]) == 4


def test_c14_r1():
    # [R1/normal] Lista com primo grande de três dígitos: 997 soma 25
    assert skjkasdkd([4, 6, 997, 100, 50]) == 25


def test_c15_r1():
    # [R1/normal] Primo com dígitos iguais: 111 não é primo (3x37); maior primo 109 soma 10
    assert skjkasdkd([111, 109, 4]) == 10


def test_c16_r1():
    # [R1/normal] Lista com apenas um primo grande de dígitos variados: 1009 soma 10
    assert skjkasdkd([1009, 1000, 8]) == 10


def test_c17_r1():
    # [R1/normal] Lista de compostos e um primo: único primo 7 soma 7
    assert skjkasdkd([4, 6, 8, 9, 10, 7]) == 7


def test_c18_r1():
    # [R1/normal] Lista com zero e negativos: negativos não são primos, maior primo 5 soma 5
    assert skjkasdkd([-7, -3, 0, 5, -2]) == 5


def test_c19_r1():
    # [R1/invalida] Lista vazia não contém primo; comportamento de erro esperado
    with pytest.raises(ValueError):
        skjkasdkd([])


def test_c20_r1():
    # [R1/invalida] Lista sem nenhum primo (somente compostos e não-primos)
    with pytest.raises(ValueError):
        skjkasdkd([0, 1, 4, 6, 8, 9, 10])


def test_c21_r1():
    # [R1/normal] Primo grande 10**6+3 (1000003 é primo) soma dos dígitos 4
    assert skjkasdkd([1000003, 4, 6]) == 4
