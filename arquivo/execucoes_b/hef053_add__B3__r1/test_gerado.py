"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma de dois inteiros positivos pequenos
    r = add(2, 3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma de 5 e 7
    r = add(5, 7)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c3_r1():
    # [R1/normal] Soma com zero à direita (elemento neutro)
    r = add(4, 0)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] Soma com zero à esquerda (elemento neutro)
    r = add(0, 9)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c5_r1():
    # [R1/normal] Soma de dois zeros
    r = add(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Soma de dois inteiros negativos
    r = add(-2, -3)
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c7_r1():
    # [R1/normal] Soma de negativo com positivo, resultado negativo
    r = add(-7, 3)
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c8_r1():
    # [R1/normal] Soma de positivo com negativo, resultado positivo
    r = add(7, -3)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c9_r1():
    # [R1/normal] Soma de números opostos resultando em zero
    r = add(5, -5)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Comutatividade: ordem dos argumentos invertida
    r = add(3, 2)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c11_r1():
    # [R1/normal] Argumentos passados como keyword
    r = add(x=10, y=15)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c12_r1():
    # [R1/normal] Um argumento posicional e outro nomeado
    r = add(6, y=1)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c13_r1():
    # [R1/fronteira] Soma de 1 com 1 (menor inteiro positivo)
    r = add(1, 1)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Soma de -1 com 1 (cruzamento do zero)
    r = add(-1, 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Soma de -1 com 0 (abaixo da fronteira do zero)
    r = add(-1, 0)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c16_r1():
    # [R1/fronteira] Soma de 0 com 1 (acima da fronteira do zero)
    r = add(0, 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Soma de grandes inteiros que ultrapassam 32 bits (sem overflow em Python)
    r = add(2147483647, 1)
    assert type(r).__name__ == 'int'
    assert r == 2147483648


def test_c18_r1():
    # [R1/fronteira] Soma de grandes inteiros negativos que ultrapassam -2^31
    r = add(-2147483648, -1)
    assert type(r).__name__ == 'int'
    assert r == -2147483649


def test_c19_r1():
    # [R1/normal] Soma de inteiro grande com inteiro pequeno
    r = add(1000000, 2)
    assert type(r).__name__ == 'int'
    assert r == 1000002


def test_c20_r1():
    # [R1/normal] Soma de inteiros de um único dígito
    r = add(9, 8)
    assert type(r).__name__ == 'int'
    assert r == 17


def test_c21_r1():
    # [R1/invalida] Entrada com float onde o tipo declarado é int (fora do domínio)
    r = add(1.5, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(3.5, rel=1e-06, abs=1e-06)
