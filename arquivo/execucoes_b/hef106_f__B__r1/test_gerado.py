"""Testes gerados pela condição B (agente) para hef106_f."""

import math

import pytest

from alvo import f


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 produz [1, 2, 6, 24, 15] (índices pares usam fatorial, ímpares usam soma 1..i)
    assert f(5) == [1, 2, 6, 24, 15]


def test_c2_r1():
    # [R1/fronteira] n=1: lista de tamanho 1; i=1 é ímpar, soma de 1 a 1 = 1
    assert f(1) == [1]


def test_c3_r1():
    # [R1/fronteira] n=0: lista vazia de tamanho 0
    assert f(0) == []


def test_c4_r1():
    # [R1/normal] n=2: i=1 ímpar (soma=1), i=2 par (fatorial=2)
    assert f(2) == [1, 2]


def test_c5_r1():
    # [R1/normal] n=3: i=1 (soma=1), i=2 (fatorial=2), i=3 ímpar (soma 1..3=6)
    assert f(3) == [1, 2, 6]


def test_c6_r1():
    # [R1/normal] n=4: i=4 par (fatorial 4!=24), confirma posição de índice par no fim da lista
    assert f(4) == [1, 2, 6, 24]


def test_c7_r1():
    # [R1/normal] n=6: verifica fatorial de i=6 (720) e soma de i=5 (15) em sequência maior
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_c8_r1():
    # [R1/normal] Tamanho da lista retornada deve ser igual a n
    assert f(10) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]
