"""Testes gerados pela condição B (agente) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna 0
    assert count_nums([]) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: -1 soma -1 (não conta), 11 soma 2 (conta), -11 soma -2 (não conta) -> 1
    assert count_nums([-1, 11, -11]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: todos com soma de dígitos > 0 -> 3
    assert count_nums([1, 1, 2]) == 3


def test_c4_r1():
    # [R1/normal] Exemplo da especificação: -123 tem dígitos com sinal -1, 2, 3, soma 4 > 0 (conta); 123 soma 6 (conta) -> 2
    assert count_nums([-123, 123]) == 2


def test_c5_r1():
    # [R1/fronteira] Zero tem soma de dígitos 0, não é > 0, não conta
    assert count_nums([0]) == 0


def test_c6_r1():
    # [R1/fronteira] -19 tem dígitos -1 e 9, soma 8 (conta); -10 tem dígitos -1 e 0, soma -1 (não conta) -> 1
    assert count_nums([-19, -10]) == 1


def test_c7_r1():
    # [R1/fronteira] Negativos com soma com sinal <= 0 não contam: -20 (soma -2), -1 (soma -1), -10 (soma -1) -> 0
    assert count_nums([-20, -1, -10]) == 0


def test_c8_r1():
    # [R1/fronteira] -55 tem dígitos -5 e -5 (soma -10, não conta); -28 tem -2 e 8 (soma 6, conta) -> 1
    assert count_nums([-28, -55]) == 1


def test_c9_r1():
    # [R1/normal] Lista somente com negativos cuja soma com sinal é <= 0 -> 0
    assert count_nums([-1, -2, -3]) == 0


def test_c10_r1():
    # [R1/normal] Inteiro positivo muito grande com soma de dígitos > 0 conta
    assert count_nums([10**30]) == 1


def test_c11_r1():
    # [R1/normal] Negativo muito grande -(10**30) tem primeiro dígito com sinal -1 e demais zeros: soma com sinal -1, não conta -> 0
    assert count_nums([-(10**30)]) == 0
