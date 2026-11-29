"""Testes gerados pela condição B (agente) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna 0 (nenhum elemento satisfaz a condição)
    assert count_nums([]) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: -1 (soma dos dígitos -1 < 0) não conta, 11 (soma 2 > 0) conta, -11 (dígitos -1 e 1, soma 0) não conta
    assert count_nums([-1, 11, -11]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: todos os elementos positivos com soma de dígitos > 0
    assert count_nums([1, 1, 2]) == 3


def test_c4_r1():
    # [R1/normal] Zero tem soma de dígitos 0, portanto não satisfaz a condição > 0
    assert count_nums([0]) == 0


def test_c5_r1():
    # [R1/normal] Exemplo da especificação: -123 tem dígitos sinalizados -1, 2, 3, soma 4 > 0, conta
    assert count_nums([-123]) == 1


def test_c6_r1():
    # [R1/fronteira] Número negativo cujo primeiro dígito sinalizado é -1 e soma dos dígitos é exatamente 0 (-19: -1 + 9 = 8 > 0, portanto conta; -10: -1 + 0 = -1, não conta)
    assert count_nums([-10]) == 0


def test_c7_r1():
    # [R1/fronteira] Negativo com soma sinalizada exatamente 0 (-11: -1 + 1 = 0) não conta
    assert count_nums([-11]) == 0


def test_c8_r1():
    # [R1/fronteira] Negativo com soma sinalizada exatamente 1 (-2 não é -1 + 2... usar -10 + ... ); caso: -1 tem soma -1, não conta
    assert count_nums([-1]) == 0


def test_c9_r1():
    # [R1/normal] Mistura de positivos e negativos: 0 não conta, -5 não conta, 5 conta, -20 (-2+0=-2) não conta, 20 conta
    assert count_nums([0, -5, 5, -20, 20]) == 2
