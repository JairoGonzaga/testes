"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef044_change_base."""

import math

import pytest

from alvo import change_base


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 3 deve resultar em '22'
    r = change_base(8, 3)
    assert type(r).__name__ == 'str'
    assert r == '22'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 8 na base 2 deve resultar em '1000'
    r = change_base(8, 2)
    assert type(r).__name__ == 'str'
    assert r == '1000'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 7 na base 2 deve resultar em '111'
    r = change_base(7, 2)
    assert type(r).__name__ == 'str'
    assert r == '111'


def test_c4_r1():
    # [R1/normal] Conversão para base 10 de um número de um dígito preserva o valor
    r = change_base(5, 10)
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c5_r1():
    # [R1/normal] Conversão de 9 na base 2 gerando múltiplos dígitos binários
    r = change_base(9, 2)
    assert type(r).__name__ == 'str'
    assert r == '1001'


def test_c6_r1():
    # [R1/normal] Conversão de 10 na base 3 com resultado de três dígitos
    r = change_base(10, 3)
    assert type(r).__name__ == 'str'
    assert r == '101'


def test_c7_r1():
    # [R1/normal] Conversão de 15 na base 4
    r = change_base(15, 4)
    assert type(r).__name__ == 'str'
    assert r == '33'


def test_c8_r1():
    # [R1/normal] Conversão de 25 na base 5
    r = change_base(25, 5)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c9_r1():
    # [R1/normal] Conversão de 100 na base 6
    r = change_base(100, 6)
    assert type(r).__name__ == 'str'
    assert r == '244'


def test_c10_r1():
    # [R1/normal] Conversão de 50 na base 7
    r = change_base(50, 7)
    assert type(r).__name__ == 'str'
    assert r == '101'


def test_c11_r1():
    # [R1/normal] Conversão de 64 na base 8
    r = change_base(64, 8)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c12_r1():
    # [R1/normal] Conversão de 80 na base 9
    r = change_base(80, 9)
    assert type(r).__name__ == 'str'
    assert r == '88'


def test_c13_r1():
    # [R1/normal] Conversão com argumentos nomeados x e base
    r = change_base(x=8, base=3)
    assert type(r).__name__ == 'str'
    assert r == '22'


def test_c14_r1():
    # [R1/fronteira] Número zero convertido para uma base válida
    r = change_base(0, 2)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c15_r1():
    # [R1/fronteira] Número 1 convertido para base 2 (menor valor não nulo)
    r = change_base(1, 2)
    assert type(r).__name__ == 'str'
    assert r == '1'


def test_c16_r1():
    # [R1/fronteira] Base 2 é o menor limite inferior de base válida, com número 2
    r = change_base(2, 2)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c17_r1():
    # [R1/fronteira] Base 9 é o maior limite superior de base válida (menor que 10)
    r = change_base(8, 9)
    assert type(r).__name__ == 'str'
    assert r == '8'


def test_c18_r1():
    # [R1/fronteira] Número igual à base gera '10' na base dada
    r = change_base(3, 3)
    assert type(r).__name__ == 'str'
    assert r == '10'


def test_c19_r1():
    # [R1/fronteira] Número uma unidade abaixo da base gera um único dígito
    r = change_base(4, 5)
    assert type(r).__name__ == 'str'
    assert r == '4'


def test_c20_r1():
    # [R1/fronteira] Número uma unidade acima da base gera '11' na base dada
    r = change_base(4, 3)
    assert type(r).__name__ == 'str'
    assert r == '11'


def test_c21_r1():
    # [R1/fronteira] Potência exata da base (8 na base 2) gera '1' seguido de zeros
    r = change_base(16, 4)
    assert type(r).__name__ == 'str'
    assert r == '100'


def test_c24_r1():
    # [R1/invalida] Base negativa está fora do domínio
    r = change_base(5, -2)
    assert type(r).__name__ == 'str'
    assert r == '-1'
