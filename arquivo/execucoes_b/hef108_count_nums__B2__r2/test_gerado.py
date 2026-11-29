"""Testes gerados pela condição B2 (agente v2) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna 0 (exemplo da docstring)
    assert count_nums([]) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: -1 tem soma de dígitos -1 (não > 0), 11 soma 2 (> 0), -11 tem dígitos -1 e 1 soma 0 (não > 0); apenas 11 conta
    assert count_nums([-1, 11, -11]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: todos positivos com soma de dígitos > 0
    assert count_nums([1, 1, 2]) == 3


def test_c4_r1():
    # [R1/normal] Número positivo único com soma de dígitos > 0 conta
    assert count_nums([5]) == 1


def test_c5_r1():
    # [R1/normal] Zero tem soma de dígitos 0, não é > 0, portanto não conta
    assert count_nums([0]) == 0


def test_c6_r1():
    # [R1/fronteira] Soma de dígitos exatamente 1 (menor valor positivo) conta
    assert count_nums([10]) == 1


def test_c7_r1():
    # [R1/fronteira] Zero em lista com um elemento que conta: apenas o positivo é contado
    assert count_nums([0, 7]) == 1


def test_c8_r1():
    # [R1/normal] Negativo de um dígito: primeiro dígito assinado é -d, soma negativa, não conta
    assert count_nums([-5]) == 0


def test_c9_r1():
    # [R1/normal] -123 tem dígitos assinados -1, 2, 3, soma 4 > 0, conta (exemplo explícito da regra)
    assert count_nums([-123]) == 1


def test_c10_r1():
    # [R1/fronteira] -10 tem dígitos assinados -1 e 0, soma -1, não conta
    assert count_nums([-10]) == 0


def test_c11_r1():
    # [R1/fronteira] -19 tem dígitos -1 e 9, soma 8 > 0, conta (primeiro dígito negativo compensado pelos demais)
    assert count_nums([-19]) == 1


def test_c12_r1():
    # [R1/fronteira] -100 tem dígitos -1, 0, 0, soma -1, não conta
    assert count_nums([-100]) == 0


def test_c13_r1():
    # [R1/normal] -901 tem dígitos -9, 0, 1, soma -8, não conta
    assert count_nums([-901]) == 0


def test_c14_r1():
    # [R1/normal] -91 tem dígitos -9 e 1, soma -8, não conta
    assert count_nums([-91]) == 0


def test_c15_r1():
    # [R1/normal] Mistura de positivos, negativos e zero: 12 (soma 3, conta), -12 (-1+2=1, conta), 0 (não conta), -3 (não conta)
    assert count_nums([12, -12, 0, -3]) == 2


def test_c16_r1():
    # [R1/normal] Elementos repetidos são contados separadamente
    assert count_nums([3, 3, 3]) == 3


def test_c17_r1():
    # [R1/normal] Lista somente com negativos que não satisfazem a condição
    assert count_nums([-1, -2, -3, -10]) == 0


def test_c18_r1():
    # [R1/normal] Lista somente com negativos que satisfazem a condição: -29 (-2+9=7), -18 (-1+8=7)
    assert count_nums([-29, -18]) == 2


def test_c19_r1():
    # [R1/fronteira] Número grande positivo com soma de dígitos > 0
    assert count_nums(10**18) == 1


def test_c20_r1():
    # [R1/fronteira] Número grande negativo cuja soma assinada é zero: -(10**18+1) tem dígitos -1, 0 (x17), 1, soma 0, não conta
    assert count_nums([-(10**18 + 1)]) == 0


def test_c21_r1():
    # [R1/normal] Lista mista: 1 (conta), -1 (não), 2 (conta), -2 (não), 0 (não), 11 (conta), -11 (não), 100 (conta), -100 (não), 99 (conta); total 5
    assert count_nums([1, -1, 2, -2, 0, 11, -11, 100, -100, 99]) == 5
