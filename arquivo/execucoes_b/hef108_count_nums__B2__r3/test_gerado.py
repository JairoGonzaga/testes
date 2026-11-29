"""Testes gerados pela condição B2 (agente v2) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna 0
    assert count_nums([]) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: -1 (soma -1 > 0? não), 11 (soma 2 > 0), -11 (dígitos -1 e 1, soma 0 não > 0) resulta em 1
    assert count_nums([-1, 11, -11]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: todos positivos com soma de dígitos > 0 resulta em 3
    assert count_nums([1, 1, 2]) == 3


def test_c4_r1():
    # [R1/normal] Número positivo único com soma de dígitos > 0 conta 1
    assert count_nums([5]) == 1


def test_c5_r1():
    # [R1/fronteira] Zero tem soma de dígitos 0, não é > 0, não conta
    assert count_nums([0]) == 0


def test_c6_r1():
    # [R1/fronteira] Zeros repetidos não contam
    assert count_nums([0, 0, 0]) == 0


def test_c7_r1():
    # [R1/normal] Negativo com primeiro dígito negativo e soma -1+2+3=4 > 0 conta (-123)
    assert count_nums([-123]) == 1


def test_c8_r1():
    # [R1/normal] Negativo cuja soma de dígitos assinados é negativa não conta (-9: soma -9)
    assert count_nums([-9]) == 0


def test_c9_r1():
    # [R1/fronteira] Negativo com soma exatamente 0 não conta (-11: -1+1)
    assert count_nums([-11]) == 0


def test_c10_r1():
    # [R1/fronteira] Negativo com soma exatamente 1 conta (-10: -1+0=-1 não; use -19: -1+9=8 conta)
    assert count_nums([-19]) == 1


def test_c11_r1():
    # [R1/fronteira] Negativo com soma assinada igual a 0 limite inferior: -10 (-1+0=-1) não conta, -2 (soma -2) não conta
    assert count_nums([-10, -2]) == 0


def test_c12_r1():
    # [R1/normal] Número de um único dígito positivo conta
    assert count_nums([7]) == 1


def test_c13_r1():
    # [R1/normal] Número positivo de vários dígitos (10 soma 1) conta
    assert count_nums([10]) == 1


def test_c14_r1():
    # [R1/normal] Número negativo de um dígito não conta (-1)
    assert count_nums([-1]) == 0


def test_c15_r1():
    # [R1/normal] Mistura: 1 e 2 contam, -5 não conta, 0 não conta, resultado 2
    assert count_nums([1, -5, 0, 2]) == 2


def test_c16_r1():
    # [R1/normal] Negativo com primeiro dígito negativo e soma positiva: -145 (-1+4+5=8) conta
    assert count_nums([-145]) == 1


def test_c17_r1():
    # [R1/normal] Negativo grande com soma negativa (-999: -9+9+9=9 conta; use -1000: -1+0+0+0=-1 não conta)
    assert count_nums([-1000]) == 0


def test_c18_r1():
    # [R1/normal] Valores grandes positivos com soma de dígitos > 0 contam
    assert count_nums([1000000, 987654321]) == 2


def test_c19_r1():
    # [R1/normal] Lista só com negativos cuja soma assinada é positiva: -19, -145 contam, -2 não
    assert count_nums([-19, -145, -2]) == 2


def test_c20_r1():
    # [R1/normal] Várias ocorrências repetidas do mesmo valor positivo são todas contadas
    assert count_nums([3, 3, 3, 3]) == 4


def test_c21_r1():
    # [R1/fronteira] Negativo com primeiro dígito 1 e soma exatamente 0 (-10 não; -1 e 1 em -11 já coberto); caso -1 sozinho não conta
    assert count_nums([-1, -11, -10]) == 0


def test_c22_r1():
    # [R1/invalida] Argumento que não é lista de inteiros (None) deve levantar TypeError
    with pytest.raises(TypeError):
        count_nums(None)
