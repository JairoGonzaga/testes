"""Testes gerados pela condição B2 (agente v2) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna 0
    assert count_nums([]) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: -1 (soma de dígitos -1, não > 0), 11 (soma 2 > 0), -11 (dígitos -1 e 1, soma 0, não > 0) resulta em 1
    assert count_nums([-1, 11, -11]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: todos positivos com soma de dígitos > 0 resulta em 3
    assert count_nums([1, 1, 2]) == 3


def test_c4_r1():
    # [R1/fronteira] Zero tem soma de dígitos 0, portanto não conta
    assert count_nums([0]) == 0


def test_c5_r1():
    # [R1/fronteira] Um único dígito positivo 1 tem soma 1 > 0 e conta
    assert count_nums([1]) == 1


def test_c6_r1():
    # [R1/fronteira] Um único negativo -1 tem soma de dígitos -1 e não conta
    assert count_nums([-1]) == 0


def test_c7_r1():
    # [R1/normal] -2 (dígito com sinal -2 não conta) e -3 não contam; lista só de negativos de um dígito resulta em 0
    assert count_nums([-2, -3, -9]) == 0


def test_c8_r1():
    # [R1/normal] -123 tem dígitos com sinal -1, 2, 3, soma 4 > 0, conta
    assert count_nums([-123]) == 1


def test_c9_r1():
    # [R1/fronteira] -12 tem dígitos com sinal -1 e 2, soma 1 > 0, conta (limite da soma igual a 1)
    assert count_nums([-12]) == 1


def test_c10_r1():
    # [R1/fronteira] -19 tem dígitos com sinal -1 e 9, soma 8 > 0, conta
    assert count_nums([-19]) == 1


def test_c11_r1():
    # [R1/fronteira] -11 tem dígitos com sinal -1 e 1, soma 0, não conta (limite exato de soma zero)
    assert count_nums([-11]) == 0


def test_c12_r1():
    # [R1/fronteira] -101 tem dígitos com sinal -1, 0, 1, soma 0, não conta
    assert count_nums([-101]) == 0


def test_c13_r1():
    # [R1/normal] -100 tem dígitos com sinal -1, 0, 0, soma -1, não conta
    assert count_nums([-100]) == 0


def test_c14_r1():
    # [R1/normal] -210 tem dígitos com sinal -2, 1, 0, soma -1, não conta
    assert count_nums([-210]) == 0


def test_c15_r1():
    # [R1/normal] -1234 tem dígitos com sinal -1, 2, 3, 4, soma 8, conta
    assert count_nums([-1234]) == 1


def test_c16_r1():
    # [R1/normal] Número grande 10**30 (soma 1) conta
    assert count_nums([10**30]) == 1


def test_c17_r1():
    # [R1/normal] Número negativo grande -(10**30) (dígito com sinal -1, demais zeros, soma -1) não conta
    assert count_nums([-(10**30)]) == 0


def test_c18_r1():
    # [R1/normal] Mistura: 0 não conta, 5 conta, -5 não conta, -15 (dígitos -1 e 5, soma 4) conta, 15 conta, resultado 3
    assert count_nums([0, 5, -5, -15, 15]) == 3


def test_c19_r1():
    # [R1/normal] Repetição de valores: cada ocorrência é contada separadamente
    assert count_nums([7, 7, 7, -7]) == 3


def test_c20_r1():
    # [R1/normal] Lista com todos os elementos válidos e contáveis, incluindo 99 e -199 (dígitos -1, 9, 9, soma 17 conta)
    assert count_nums([99, -199, 1000]) == 3


def test_c21_r1():
    # [R1/normal] Lista com apenas elementos que não contam (zero, negativos com soma não positiva) resulta em 0
    assert count_nums([0, -11, -101, -100]) == 0


def test_c22_r1():
    # [R1/normal] Exemplo: -1 não conta, 2 conta, -3 não conta, 4 conta; resultado 2
    assert count_nums([-1, 2, -3, 4]) == 2
