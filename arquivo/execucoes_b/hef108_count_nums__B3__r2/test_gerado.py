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
    # [R1/normal] Exemplo da docstring com negativo e positivos: [-1, 11, -11] retorna 1
    r = count_nums([-1, 11, -11])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Todos os elementos de um dígito positivos
    r = count_nums([1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Único elemento positivo de um dígito
    r = count_nums([5])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Único elemento negativo de um dígito (soma de dígitos assinados = -1 < 0)
    r = count_nums([-5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Zero não tem soma > 0
    r = count_nums([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Número positivo com múltiplos dígitos (1+2=3 > 0)
    r = count_nums([12])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] Negativo de dois dígitos -12: dígitos assinados -1 e 2, soma 1 > 0
    r = count_nums([-12])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] Negativo de dois dígitos -21: dígitos assinados -2 e 1, soma -1, não conta
    r = count_nums([-21])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Negativo -123 do exemplo da docstring: -1+2+3=4 > 0, conta
    r = count_nums([-123])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/normal] Mistura de positivos e negativos com soma de dígitos variada
    r = count_nums([10, -10, 0, 3, -3])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/fronteira] Soma de dígitos exatamente 0 (fronteira): 19 tem soma 10, mas -19 tem -1+9=8; caso com soma 0 é -11 (-1+1=0), não conta
    r = count_nums([-11])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Soma de dígitos exatamente 1 (limite inferior de > 0): -10 tem -1+0=-1; 10 tem 1, conta
    r = count_nums([10])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Negativo com soma de dígitos assinados exatamente 1: -20 (-2+0=-2) não conta; -110 (-1+1+0=0) não conta; -111 (-1+1+1=1) conta
    r = count_nums([-111])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Negativo com soma exatamente 0 pelo lado oposto: -1 seguido de dígitos que somam 1 (-101: -1+0+1=0) não conta
    r = count_nums([-101])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Negativo com soma exatamente 1 para confirmar fronteira: -1001 não conta? -1+0+0+1=0; usar -1002 (-1+0+0+2=1), conta
    r = count_nums([-1002])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Valor de um dígito no limite inferior negativo: -1 sozinho tem soma -1, não conta
    r = count_nums([-1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] Lista com apenas negativos que não contam e um que conta
    r = count_nums([-21, -12, -5, -123])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/normal] Lista com elementos repetidos contados individualmente
    r = count_nums([7, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c20_r1():
    # [R1/normal] Números positivos grandes com muitos dígitos
    r = count_nums([1234, 9999, 100])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c21_r1():
    # [R1/normal] Negativo grande -9999: -9+9+9+9=18 > 0, conta
    r = count_nums([-9999])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/invalida] Entrada com tupla em vez de lista (tipo de sequência alternativo)
    r = count_nums((1, -2, 3))
    assert type(r).__name__ == 'int'
    assert r == 2
