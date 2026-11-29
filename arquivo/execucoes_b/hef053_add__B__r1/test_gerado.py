"""Testes gerados pela condição B (agente) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma de dois inteiros positivos (2 + 3)
    assert add(2, 3) == 5


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma de dois inteiros positivos (5 + 7)
    assert add(5, 7) == 12


def test_c3_r1():
    # [R1/normal] Soma com argumentos passados por nome (kwargs)
    assert add(x=10, y=4) == 14


def test_c4_r1():
    # [R1/normal] Soma de número negativo com positivo resulta em valor negativo
    assert add(-3, 1) == -2


def test_c5_r1():
    # [R1/normal] Soma de dois números negativos
    assert add(-4, -6) == -10


def test_c6_r1():
    # [R1/fronteira] Soma com zero como elemento neutro (0 + 0)
    assert add(0, 0) == 0


def test_c7_r1():
    # [R1/fronteira] Soma com zero à esquerda não altera o outro operando
    assert add(0, 9) == 9


def test_c8_r1():
    # [R1/fronteira] Soma com zero à direita não altera o outro operando
    assert add(9, 0) == 9


def test_c9_r1():
    # [R1/fronteira] Soma de números com sinais opostos que se anulam
    assert add(7, -7) == 0


def test_c10_r1():
    # [R1/fronteira] Soma de inteiros muito grandes (além de 64 bits)
    assert add(10**30, 10**30) == 2*10**30


def test_c11_r1():
    # [R1/fronteira] Soma de número grande positivo com grande negativo
    assert add(10**20, -10**20) == 0
