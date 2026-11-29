"""Testes gerados pela condição B2 (agente v2) para hef100_make_a_pile."""

import math

import pytest

from alvo import make_a_pile


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=3 (ímpar) gera níveis 3, 5, 7
    assert make_a_pile(3) == [3, 5, 7]


def test_c2_r1():
    # [R1/normal] n=4 (par) gera níveis pares a partir de n: 4, 6, 8, 10
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_c3_r1():
    # [R1/fronteira] n=1 (menor entrada positiva, ímpar): apenas um nível com 1 pedra
    assert make_a_pile(1) == [1]


def test_c4_r1():
    # [R1/fronteira] n=2 (menor número par positivo): dois níveis, 2 e 4
    assert make_a_pile(2) == [2, 4]


def test_c5_r1():
    # [R1/normal] n=5 (ímpar): primeiro nível com 5 pedras, depois incrementos de 2
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_c6_r1():
    # [R1/normal] n=6 (par): sequência de pares começando em 6
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_c7_r1():
    # [R1/normal] n=7 (ímpar): comprimento da lista é n e valores são ímpares consecutivos a partir de 7
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_c8_r1():
    # [R1/normal] n=8 (par): oito níveis pares começando em 8
    assert make_a_pile(8) == [8, 10, 12, 14, 16, 18, 20, 22]


def test_c9_r1():
    # [R1/normal] n=10 (par): dez níveis pares começando em 10
    assert make_a_pile(10) == [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]


def test_c10_r1():
    # [R1/normal] n=9 (ímpar): nove níveis ímpares começando em 9
    assert make_a_pile(9) == [9, 11, 13, 15, 17, 19, 21, 23, 25]


def test_c11_r1():
    # [R1/normal] Primeiro elemento da lista é sempre n (verificado com n=12, par)
    assert make_a_pile(12) == [12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34]


def test_c12_r1():
    # [R1/normal] n=11 (ímpar): onze níveis ímpares a partir de 11
    assert make_a_pile(11) == [11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]


def test_c13_r1():
    # [R1/normal] n=15 (ímpar): comprimento de n níveis, incrementos de 2 a partir de 15
    assert make_a_pile(15) == [15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43]


def test_c14_r1():
    # [R1/normal] n=20 (par): vinte níveis pares começando em 20
    assert make_a_pile(20) == [20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58]


def test_c17_r1():
    # [R1/normal] Os valores de cada nível seguem a paridade de n: para n=13 todos os níveis são ímpares
    assert make_a_pile(13) == [13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37]


def test_c18_r1():
    # [R1/normal] Para n par, todos os níveis são pares: n=14
    assert make_a_pile(14) == [14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]


def test_c21_r1():
    # [R1/invalida] n=0 não é inteiro positivo: a regra exige n positivo
    with pytest.raises(ValueError):
        make_a_pile(0)


def test_c22_r1():
    # [R1/invalida] n negativo não é inteiro positivo
    with pytest.raises(ValueError):
        make_a_pile(-3)


def test_c23_r1():
    # [R1/invalida] n=-1 (negativo, fronteira abaixo de 1)
    with pytest.raises(ValueError):
        make_a_pile(-1)


def test_c20_r1():
    # [R1/normal] n=16 (par): dezesseis níveis pares começando em 16
    assert make_a_pile(16) == [16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46]


def test_c30_r1():
    # [R1/invalida] n=-100 (negativo grande): deve ser rejeitado por não ser inteiro positivo
    with pytest.raises(ValueError):
        make_a_pile(-100)
