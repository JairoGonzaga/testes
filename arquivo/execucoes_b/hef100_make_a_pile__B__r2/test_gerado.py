"""Testes gerados pela condição B (agente) para hef100_make_a_pile."""

import math

import pytest

from alvo import make_a_pile


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n ímpar (3) gera sequência de ímpares a partir de n
    assert make_a_pile(3) == [3, 5, 7]


def test_c2_r1():
    # [R1/normal] n par (4) gera sequência de pares a partir de n
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_c3_r1():
    # [R1/normal] n = 1 (ímpar, menor inteiro positivo) produz um único nível com 1 pedra
    assert make_a_pile(1) == [1]


def test_c4_r1():
    # [R1/fronteira] n = 2 (menor inteiro par positivo) produz dois níveis: 2 e o próximo par 4
    assert make_a_pile(2) == [2, 4]


def test_c5_r1():
    # [R1/normal] n = 5 (ímpar) gera 5 níveis com ímpares consecutivos a partir de 5
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_c6_r1():
    # [R1/normal] n = 6 (par) gera 6 níveis com pares consecutivos a partir de 6
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_c7_r1():
    # [R1/normal] O comprimento da lista retornada é igual a n (verificado com n = 7)
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]
