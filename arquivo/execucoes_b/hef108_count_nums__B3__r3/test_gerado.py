"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/normal] lista vazia retorna 0
    r = count_nums([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] exemplo da docstring: [-1, 11, -11] retorna 1
    r = count_nums([-1, 11, -11])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] exemplo da docstring: [1, 1, 2] retorna 3
    r = count_nums([1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] único elemento positivo com soma de dígitos > 0
    r = count_nums([5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] único elemento negativo simples, primeiro dígito assinado -5 (soma -5, não conta)
    r = count_nums([-5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] negativo de dois dígitos -12: dígitos assinados -1 e 2, soma 1 > 0, conta
    r = count_nums([-12])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] negativo -21: dígitos assinados -2 e 1, soma -1, não conta
    r = count_nums([-21])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] zero: soma de dígitos 0, não é > 0, não conta
    r = count_nums([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] soma exatamente 1 deve contar (limite inferior de > 0)
    r = count_nums([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/fronteira] soma exatamente 0 com dígitos positivos (10 -> 1+0=1, mas 0 isolado não conta); caso de soma zero com negativo: -10 -> -1+0=-1
    r = count_nums([-10])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] negativo -1 isolado: soma -1, não conta
    r = count_nums([-1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] negativo -2 com dígito 1 à direita: -10 não conta, -19 -> -1+9=8 conta
    r = count_nums([-19])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/normal] positivos com múltiplos dígitos: 10 (soma 1), 99, 123
    r = count_nums([10, 99, 123])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/normal] mistura de positivos e negativos com somas variadas
    r = count_nums([3, -3, 0, -14, 22])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c15_r1():
    # [R1/normal] todos os elementos são zero, nenhum conta
    r = count_nums([0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] todos negativos que não contam: -2, -11, -20
    r = count_nums([-2, -11, -20])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] negativo de três dígitos -123: dígitos -1,2,3, soma 4 > 0, conta
    r = count_nums([-123])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] negativo -100: dígitos -1,0,0, soma -1, não conta
    r = count_nums([-100])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] lista com repetições de elementos que contam
    r = count_nums([7, 7, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c20_r1():
    # [R1/normal] lista mista maior, misturando casos que contam e não contam
    r = count_nums([-1, 2, -3, 4, -5, 6, 0, -7, 8])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c21_r1():
    # [R1/normal] negativos que resultam em soma positiva: -91 (-9+1=-8 não conta), -39 (-3+9=6 conta)
    r = count_nums([-91, -39])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/fronteira] soma de dígitos exatamente 0 para positivo: 0 já coberto; testar 0 misturado com 1
    r = count_nums([0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c23_r1():
    # [R1/normal] elemento grande positivo 999 e negativo -999 (soma -9+9+9=9, conta)
    r = count_nums([999, -999])
    assert type(r).__name__ == 'int'
    assert r == 2
