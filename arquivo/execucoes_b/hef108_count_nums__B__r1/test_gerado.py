"""Testes gerados pela condição B (agente) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna 0, pois não há elementos
    assert count_nums([]) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: -1 (soma dos dígitos com sinal -1+1=0, não > 0), 11 (soma 2 > 0), -11 (soma -1+1=0, não > 0); apenas 11 conta
    assert count_nums([-1, 11, -11]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos positivos com soma de dígitos > 0
    assert count_nums([1, 1, 2]) == 3


def test_c4_r1():
    # [R1/normal] Número negativo cujo primeiro dígito com sinal é negativo e a soma resultante é > 0: -123 tem dígitos -1, 2, 3, soma 4 > 0, deve contar
    assert count_nums([-123]) == 1


def test_c5_r1():
    # [R1/normal] Número negativo cuja soma com sinal é negativa não conta: -123 tem dígitos -1,2,3 (soma 4), mas -999 tem dígitos -9,9,9 (soma 9); exemplo com soma negativa: -900 tem dígitos -9,0,0 (soma -9), não deve
    assert count_nums([-900]) == 0


def test_c6_r1():
    # [R1/fronteira] Zero tem soma de dígitos 0, portanto não é > 0 e não conta
    assert count_nums([0]) == 0


def test_c7_r1():
    # [R1/fronteira] Número positivo de um dígito igual a 1 tem soma 1 > 0 e conta
    assert count_nums([1]) == 1


def test_c8_r1():
    # [R1/fronteira] Número negativo de um dígito -1 tem soma com sinal -1, não é > 0 e não conta
    assert count_nums([-1]) == 0


def test_c9_r1():
    # [R1/normal] Número negativo -10 tem dígitos -1 e 0, soma -1, não conta
    assert count_nums([-10]) == 0


def test_c10_r1():
    # [R1/normal] Número negativo -19 tem dígitos -1 e 9, soma 8 > 0, conta
    assert count_nums([-19]) == 1
