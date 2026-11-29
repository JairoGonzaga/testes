"""Testes gerados pela condição B2 (agente v2) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: um único dígito ímpar retorna ele mesmo
    assert digits(1) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os dígitos pares retornam 0
    assert digits(4) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 235 tem ímpares 3 e 5, produto 15
    assert digits(235) == 15


def test_c4_r1():
    # [R1/normal] Único dígito ímpar 3 retorna 3
    assert digits(3) == 3


def test_c5_r1():
    # [R1/normal] Único dígito ímpar 9 retorna 9
    assert digits(9) == 9


def test_c6_r1():
    # [R1/normal] Único dígito par 2 retorna 0
    assert digits(2) == 0


def test_c7_r1():
    # [R1/normal] Único dígito par 8 retorna 0
    assert digits(8) == 0


def test_c8_r1():
    # [R1/normal] Ímpares 1 e 3 (12 não, pois 2 é par; 13 tem ímpares 1 e 3) produto 3
    assert digits(13) == 3


def test_c9_r1():
    # [R1/normal] Ímpares 1, 3 e 5 em 135 produto 15
    assert digits(135) == 15


def test_c10_r1():
    # [R1/normal] Ímpares 7 e 9 em 79 produto 63
    assert digits(79) == 63


def test_c11_r1():
    # [R1/normal] Dígitos pares 2, 4, 6 e 8 sem ímpares retornam 0
    assert digits(2468) == 0


def test_c12_r1():
    # [R1/normal] Ímpar 1 e par 2 em 12 produto 1 (par é ignorado)
    assert digits(12) == 1


def test_c13_r1():
    # [R1/normal] Ímpares 3 e 5 em 352 produto 15 (par 2 ignorado)
    assert digits(352) == 15


def test_c14_r1():
    # [R1/normal] Ímpares 1, 1, 1 em 111 produto 1 (repetição)
    assert digits(111) == 1


def test_c15_r1():
    # [R1/normal] Ímpares 9, 9, 9 em 999 produto 729
    assert digits(999) == 729


def test_c16_r1():
    # [R1/normal] Número com zeros e ímpares 1 e 5 em 1058 produto 5
    assert digits(1058) == 5


def test_c17_r1():
    # [R1/normal] Dígitos 1, 3, 5, 7, 9 produto 945
    assert digits(13579) == 945


def test_c18_r1():
    # [R1/normal] Número grande com ímpares 3 e 7 em 2375 produto 21
    assert digits(2375) == 21


def test_c19_r1():
    # [R1/normal] Zero contém apenas dígito par 0, todos pares, retorna 0
    assert digits(0) == 0


def test_c20_r1():
    # [R1/fronteira] Fronteira: 10 tem ímpar 1 e par 0, retorna 1
    assert digits(10) == 1


def test_c21_r1():
    # [R1/fronteira] Fronteira: 20 tem apenas par 2 e 0, retorna 0
    assert digits(20) == 0


def test_c22_r1():
    # [R1/fronteira] Fronteira: 11 com dois ímpares iguais 1, retorna 1
    assert digits(11) == 1


def test_c23_r1():
    # [R1/fronteira] Fronteira: 100 com único ímpar 1 e zeros, retorna 1
    assert digits(100) == 1


def test_c24_r1():
    # [R1/fronteira] Fronteira: 1000000 com único ímpar 1 retorna 1
    assert digits(1000000) == 1


def test_c25_r1():
    # [R1/fronteira] Fronteira: número muito grande 10**30 com único ímpar 1 retorna 1
    assert digits(10**30) == 1


def test_c26_r1():
    # [R1/invalida] Entrada negativa fora do domínio de inteiros positivos
    with pytest.raises(ValueError):
        digits(-1)


def test_c27_r1():
    # [R1/invalida] Entrada zero não é inteiro positivo, o comportamento não é definido pelas regras
    assert digits(0) == 0
