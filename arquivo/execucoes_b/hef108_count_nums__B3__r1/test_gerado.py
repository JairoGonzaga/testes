"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef108_count_nums."""

import math

import pytest

from alvo import count_nums


def test_c1_r1():
    # [R1/normal] Lista vazia retorna 0
    r = count_nums([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com negativo e positivos misturados
    r = count_nums([-1, 11, -11])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Todos os elementos positivos com soma de dígitos > 0
    r = count_nums([1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Um único elemento positivo
    r = count_nums([5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Um único elemento negativo com dígitos (-123 do exemplo da regra)
    r = count_nums([-123])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Número de vários dígitos positivo
    r = count_nums([123])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Lista somente com negativos de um dígito
    r = count_nums([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Negativo cujo primeiro dígito assinado é negativo, mas soma dos dígitos é positiva (-12 -> -1+2=1)
    r = count_nums([-12])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] Negativo cujos dígitos somam zero (-10 -> -1+0=-1, ou -11 -> -1+1=0)
    r = count_nums([-11])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Zero: soma de dígitos é 0, não deve contar
    r = count_nums([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] Zero misturado com positivo
    r = count_nums([0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Soma de dígitos exatamente 1 (menor valor positivo)
    r = count_nums([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Negativo com soma de dígitos exatamente 0 vs 1 no mesmo array
    r = count_nums([-10, -9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Negativo -1 (menor magnitude negativa), soma -1 não conta
    r = count_nums([-1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] Número com zeros internos positivo (101 -> soma 2)
    r = count_nums([101])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/normal] Negativo com zeros internos (-101 -> -1+0+1=0, não conta)
    r = count_nums([-101])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Negativo de dois dígitos com soma positiva (-21 -> -2+1=-1, não conta)
    r = count_nums([-21])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] Mistura de positivos, negativos e zero
    r = count_nums([0, -1, 2, -3, 45, -67])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/normal] Repetição de elementos é contada individualmente
    r = count_nums([7, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c20_r1():
    # [R1/normal] Negativo de três dígitos com soma positiva (-199 -> -1+9+9=17)
    r = count_nums([-199])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Lista de tamanho moderado com vários tipos de valor
    r = count_nums([10, -10, 20, -20, 30, -30])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c22_r1():
    # [R1/fronteira] Apenas zeros retorna 0
    r = count_nums([0, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/normal] Número negativo de dígito único -9 (soma -9, não conta)
    r = count_nums([-9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c24_r1():
    # [R1/normal] Número positivo grande de dígitos simples somando > 0
    r = count_nums([9999])
    assert type(r).__name__ == 'int'
    assert r == 1
