"""Testes gerados pela condição B (agente) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Um único dígito ímpar devolve ele mesmo como produto
    assert digits(1) == 1


def test_c2_r1():
    # [R1/normal] Um único dígito par, sem dígitos ímpares, devolve 0
    assert digits(4) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: produto dos dígitos ímpares 2, 3 e 5 em 235 é 15
    assert digits(235) == 15


def test_c4_r1():
    # [R1/normal] Número com todos os dígitos ímpares: produto de 1, 3 e 5 é 15
    assert digits(135) == 15


def test_c5_r1():
    # [R1/normal] Número com todos os dígitos pares devolve 0
    assert digits(2468) == 0


def test_c6_r1():
    # [R1/normal] Dígitos pares são ignorados: apenas o 5 e o 7 entram no produto, resultando em 35
    assert digits(5274) == 35


def test_c7_r1():
    # [R1/normal] Dígitos ímpares repetidos entram no produto: 3*3*3 = 27
    assert digits(333) == 27


def test_c8_r1():
    # [R1/fronteira] Menor entrada positiva possível com um dígito ímpar, o próprio 1
    assert digits(1) == 1


def test_c9_r1():
    # [R1/fronteira] Zero à direita e à esquerda de um dígito ímpar não altera o produto (10 tem dígito ímpar 1 e dígito par 0, resultando em 1)
    assert digits(10) == 1


def test_c10_r1():
    # [R1/fronteira] Número grande com dígitos ímpares e pares misturados, verificando o produto sem overflow
    assert digits(10**20 + 1) == 1
