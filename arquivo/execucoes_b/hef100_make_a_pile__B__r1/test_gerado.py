"""Testes gerados pela condição B (agente) para hef100_make_a_pile."""

import math

import pytest

from alvo import make_a_pile


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n ímpar (3) gera sequência de ímpares a partir de n
    assert make_a_pile(3) == [3, 5, 7]


def test_c2_r1():
    # [R1/normal] n par (4) gera sequência de pares a partir de n, com o primeiro nível igual a n
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_c3_r1():
    # [R1/fronteira] n=1 (menor inteiro positivo, ímpar): pilha com um único nível contendo 1 pedra
    assert make_a_pile(1) == [1]


def test_c4_r1():
    # [R1/fronteira] n=2 (menor inteiro par positivo): pilha com dois níveis
    assert make_a_pile(2) == [2, 4]


def test_c5_r1():
    # [R1/normal] Número de níveis retornados é exatamente n (verificado com n=5, ímpar)
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_c6_r1():
    # [R1/normal] Primeiro elemento da lista é sempre n, com n par maior (6)
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_c7_r1():
    # [R1/invalida] n igual a zero está fora do domínio de inteiros positivos definido na regra
    with pytest.raises(ValueError):
        make_a_pile(0)


def test_c8_r1():
    # [R1/invalida] n negativo está fora do domínio de inteiros positivos definido na regra
    with pytest.raises(ValueError):
        make_a_pile(-3)
