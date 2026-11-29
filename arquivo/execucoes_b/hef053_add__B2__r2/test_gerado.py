"""Testes gerados pela condição B2 (agente v2) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma 2 + 3 resulta em 5
    assert add(2, 3) == 5


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma 5 + 7 resulta em 12
    assert add(5, 7) == 12


def test_c3_r1():
    # [R1/normal] Soma de zero à esquerda: 0 + 0 resulta em 0
    assert add(0, 0) == 0


def test_c4_r1():
    # [R1/normal] Zero como primeiro operando não altera o segundo
    assert add(0, 7) == 7


def test_c5_r1():
    # [R1/normal] Zero como segundo operando não altera o primeiro
    assert add(7, 0) == 7


def test_c6_r1():
    # [R1/normal] Soma de dois inteiros positivos maiores
    assert add(100, 250) == 350


def test_c7_r1():
    # [R1/normal] Soma com operando negativo resultando em número positivo
    assert add(-3, 10) == 7


def test_c8_r1():
    # [R1/normal] Soma com operando negativo resultando em número negativo
    assert add(-3, 1) == -2


def test_c9_r1():
    # [R1/normal] Soma de dois negativos resulta em negativo
    assert add(-4, -6) == -10


def test_c10_r1():
    # [R1/normal] Soma de números opostos resulta em zero
    assert add(15, -15) == 0


def test_c11_r1():
    # [R1/normal] Soma com ambos os argumentos passados como keyword
    assert add(x=2, y=3) == 5


def test_c12_r1():
    # [R1/normal] Soma com argumentos posicional e keyword combinados
    assert add(9, y=4) == 13


def test_c13_r1():
    # [R1/fronteira] Soma de 1 + 1 no menor inteiro positivo não-zero
    assert add(1, 1) == 2


def test_c14_r1():
    # [R1/fronteira] Soma de -1 + 1 cancela para zero na fronteira do sinal
    assert add(-1, 1) == 0


def test_c15_r1():
    # [R1/fronteira] Soma de -1 + 0 no limite entre negativo e zero
    assert add(-1, 0) == -1


def test_c16_r1():
    # [R1/fronteira] Soma de inteiros grandes sem overflow (inteiros arbitrários do Python)
    assert add(10**30, 10**30) == 2*10**30


def test_c17_r1():
    # [R1/fronteira] Soma de inteiro enorme negativo com inteiro enorme positivo resultando em zero
    assert add(-10**30, 10**30) == 0


def test_c18_r1():
    # [R1/fronteira] Soma de inteiro grande com pequeno mantém precisão
    assert add(10**20, 1) == 10**20+1


def test_c19_r1():
    # [R1/normal] Comutatividade: add(x, y) é igual a add(y, x) para x=3, y=8
    assert add(8, 3) == 11


def test_c20_r1():
    # [R1/normal] Soma de inteiro grande negativo com positivo pequeno
    assert add(-1000, 999) == -1


def test_c21_r1():
    # [R1/normal] Soma com ambos os argumentos como keyword em ordem invertida (y antes de x) produz o mesmo resultado
    assert add(y=10, x=-4) == 6


def test_c22_r1():
    # [R1/normal] Soma de inteiros de um dígito com resultado de dois dígitos
    assert add(9, 9) == 18
