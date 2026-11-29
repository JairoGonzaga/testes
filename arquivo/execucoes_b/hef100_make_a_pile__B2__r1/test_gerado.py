"""Testes gerados pela condição B2 (agente v2) para hef100_make_a_pile."""

import math

import pytest

from alvo import make_a_pile


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=3 (ímpar) gera níveis 3, 5, 7
    assert make_a_pile(3) == [3, 5, 7]


def test_c2_r1():
    # [R1/normal] n=1 (ímpar, menor entrada positiva) gera apenas o primeiro nível com 1 pedra
    assert make_a_pile(1) == [1]


def test_c3_r1():
    # [R1/normal] n=2 (par) gera níveis 2, 4
    assert make_a_pile(2) == [2, 4]


def test_c4_r1():
    # [R1/normal] n=4 (par) gera níveis 4, 6, 8, 10
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_c5_r1():
    # [R1/normal] n=5 (ímpar) gera níveis 5, 7, 9, 11, 13
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_c6_r1():
    # [R1/normal] n=6 (par) gera níveis 6, 8, 10, 12, 14, 16
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_c7_r1():
    # [R1/normal] n=7 (ímpar) gera 7 níveis começando em 7, de dois em dois
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


def test_c8_r1():
    # [R1/normal] n=8 (par) gera 8 níveis começando em 8, de dois em dois
    assert make_a_pile(8) == [8, 10, 12, 14, 16, 18, 20, 22]


def test_c9_r1():
    # [R1/normal] n=10 (par): o tamanho da lista é n e o primeiro elemento é n
    assert make_a_pile(10) == [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]


def test_c10_r1():
    # [R1/normal] n=9 (ímpar) gera 9 níveis começando em 9
    assert make_a_pile(9) == [9, 11, 13, 15, 17, 19, 21, 23, 25]


def test_c11_r1():
    # [R1/fronteira] Fronteira ímpar/par: n=1 e n=2 produzem a transição de paridade do primeiro passo (1 -> [1]; 2 -> [2, 4])
    assert make_a_pile(2) == [2, 4]


def test_c12_r1():
    # [R1/fronteira] O último nível de uma pilha de tamanho n é n + 2*(n-1) = 3n-2 para n=3 (ímpar): último valor 7
    assert make_a_pile(3) == [3, 5, 7]


def test_c13_r1():
    # [R1/normal] n=12 (par) com valores maiores: primeiro nível 12 e cada nível seguinte +2
    assert make_a_pile(12) == [12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34]


def test_c14_r1():
    # [R1/normal] n=15 (ímpar) com valores maiores: primeiro nível 15 e cada nível seguinte +2
    assert make_a_pile(15) == [15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43]


def test_c15_r1():
    # [R1/normal] Número de níveis retornados é exatamente n (n=20, par)
    assert make_a_pile(20) == [20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58]


def test_c16_r1():
    # [R1/normal] Número de níveis retornados é exatamente n (n=21, ímpar)
    assert make_a_pile(21) == [21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61]


def test_c17_r1():
    # [R1/normal] Cada elemento da lista é inteiro (tipo int) para n=5
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_c20_r1():
    # [R1/invalida] n=0 não é inteiro positivo, portanto está fora do domínio da regra
    with pytest.raises(ValueError):
        make_a_pile(0)


def test_c21_r1():
    # [R1/invalida] n negativo não é inteiro positivo, portanto está fora do domínio da regra
    with pytest.raises(ValueError):
        make_a_pile(-3)


def test_c22_r1():
    # [R1/invalida] n não inteiro (float 2.5) está fora do domínio de inteiros positivos
    with pytest.raises(TypeError):
        make_a_pile(2.5)
