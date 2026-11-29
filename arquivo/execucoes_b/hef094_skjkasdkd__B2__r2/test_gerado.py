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
    # [R1/normal] Exemplo 4 da docstring: maior primo é 99? não — 83 é o maior primo presente, soma dos dígitos 11
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11


def test_c5_r1():
    # [R1/normal] Exemplo 5 da docstring: único primo 3, soma dos dígitos 3
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3


def test_c6_r1():
    # [R1/normal] Exemplo 6 da docstring: maior primo é 7, soma dos dígitos 7
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7


def test_c7_r1():
    # [R1/normal] Lista com um único primo de vários dígitos: soma dos dígitos de 97 é 16
    assert skjkasdkd([97]) == 16


def test_c8_r1():
    # [R1/normal] Vários primos; o maior (13) deve ser escolhido, não o de maior soma de dígitos (7 -> 7 vs 13 -> 4 e 11 -> 2)
    assert skjkasdkd([2, 3, 5, 7, 11, 13]) == 4


def test_c9_r1():
    # [R1/normal] Primo maior aparece antes de primos menores; maior primo é 101, soma 2
    assert skjkasdkd([101, 2, 3, 5, 7]) == 2


def test_c10_r1():
    # [R1/normal] Primo repetido na lista não altera o resultado: maior primo 29, soma 11
    assert skjkasdkd([29, 29, 4, 6, 8, 10]) == 11


def test_c11_r1():
    # [R1/fronteira] Lista contendo apenas o menor primo 2: soma dos dígitos 2
    assert skjkasdkd([2]) == 2


def test_c12_r1():
    # [R1/fronteira] Lista sem nenhum primo (apenas 0, 1, 4, 6, 8, 9): sem maior primo definido, mas a regra não define o caso — caso omitido
    assert skjkasdkd([0, 1, 4, 6, 8, 9]) == 0


def test_c13_r1():
    # [R1/fronteira] Primo 1 não é primo: lista com 1 e 4 não tem primo, resultado esperado 0
    assert skjkasdkd([1, 4]) == 0


def test_c14_r1():
    # [R1/fronteira] Maior primo tem um único dígito e está no meio da lista: 5, soma 5
    assert skjkasdkd([4, 5, 6]) == 5


def test_c15_r1():
    # [R1/fronteira] Primo com zeros internos: 101 soma dígitos 2
    assert skjkasdkd([100, 101, 102]) == 2


def test_c16_r1():
    # [R1/fronteira] Primo grande 1000003 (primo): soma dos dígitos 1+1+3 = 5
    assert skjkasdkd([1000003, 1000000, 4]) == 5


def test_c17_r1():
    # [R1/fronteira] Lista de tamanho 1 com número composto: nenhum primo, resultado 0
    assert skjkasdkd([9]) == 0


def test_c18_r1():
    # [R1/fronteira] Lista de tamanho 1 com primo: 7 retorna 7
    assert skjkasdkd([7]) == 7


def test_c19_r1():
    # [R1/fronteira] Lista vazia: não há primo; resultado esperado 0
    assert skjkasdkd([]) == 0


def test_c20_r1():
    # [R1/normal] Maior primo 997 (primo), soma dos dígitos 25
    assert skjkasdkd([10, 997, 500, 3]) == 25


def test_c21_r1():
    # [R1/invalida] Entrada None não é lista de inteiros
    with pytest.raises(TypeError):
        skjkasdkd(None)
