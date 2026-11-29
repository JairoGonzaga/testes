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
    # [R1/normal] n ímpar (5): primeiro nível é n e os seguintes são os próximos ímpares
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_c4_r1():
    # [R1/normal] n par (6): primeiro nível é n e os seguintes são os próximos pares
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_c5_r1():
    # [R1/fronteira] menor entrada positiva (n=1, ímpar): lista com um único nível
    assert make_a_pile(1) == [1]


def test_c6_r1():
    # [R1/fronteira] n=2 (par): menor entrada par, lista com dois níveis
    assert make_a_pile(2) == [2, 4]


def test_c7_r1():
    # [R1/normal] o tamanho da lista retornada é exatamente n
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_c8_r1():
    # [R1/normal] o primeiro elemento da lista é sempre n (n par)
    assert make_a_pile(10) == [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]
