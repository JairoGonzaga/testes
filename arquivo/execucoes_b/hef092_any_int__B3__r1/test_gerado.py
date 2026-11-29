"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] x é a soma de y e z (5 = 2 + 3), inteiros positivos
    r = any_int(5, 2, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] y é a soma de x e z (5 = 2 + 3, y no meio)
    r = any_int(2, 5, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] z é a soma de x e y (5 = 2 + 3, z no fim)
    r = any_int(2, 3, 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] exemplo da docstring: 5, 2, 7 com z = x + y? nenhuma das três igualdades vale com 5 = 2 + 7? nenhuma; caso de conferência
    r = any_int(5, 2, 7)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] exemplo da docstring com negativo: 1 = 3 + (-2), y e z com sinais opostos
    r = any_int(3, -2, 1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] nenhuma igualdade vale, inteiros (3, 2, 2)
    r = any_int(3, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] nenhuma igualdade vale, inteiros todos diferentes
    r = any_int(1, 2, 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] soma de negativos: -1 = -2 + 1, z é soma de x e y com negativos
    r = any_int(-2, 1, -1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] todos zero: 0 = 0 + 0 é verdadeiro
    r = any_int(0, 0, 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] zero como um dos termos: 4 = 4 + 0
    r = any_int(4, 4, 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] quase-igualdade: 5 diferente de 2 + 2
    r = any_int(5, 2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] igualdade vale: 6 = 2 + 4
    r = any_int(6, 2, 4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] inteiro grande: 1000000 = 999999 + 1
    r = any_int(1000000, 999999, 1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] mesmo valor repetido sem igualdade: 3, 3, 3 (3 diferente de 6)
    r = any_int(3, 3, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] negativo vs positivo com soma zero: 0 = -3 + 3
    r = any_int(0, -3, 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/invalida] float no primeiro argumento, mesmo que a soma bata (3.6 não é inteiro)
    r = any_int(3.6, 1.6, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/invalida] float inteiro-valorado (2.0) no segundo argumento: não é do tipo inteiro
    r = any_int(5, 2.0, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/invalida] float não inteiro com soma batendo: 5.5 = 2.5 + 3
    r = any_int(5.5, 2.5, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] exemplo da docstring: 3.6, -2.2, 2 retorna False
    r = any_int(3.6, -2.2, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] string no lugar de inteiro, fora do domínio; apenas verifica que não é inteiro
    r = any_int('5', 2, 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] booleano como termo, não é inteiro segundo as regras
    r = any_int(3, True, 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/invalida] float com parte fracionária no terceiro argumento
    r = any_int(4, 2, 2.5)
    assert type(r).__name__ == 'bool'
    assert r == False
