"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef100_make_a_pile."""

import math

import pytest

from alvo import make_a_pile


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com n ímpar: pilha de 3 níveis deve ser [3, 5, 7]
    r = make_a_pile(3)
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 7]


def test_c2_r1():
    # [R1/normal] n par pequeno: próximos níveis são pares, 4 -> [4, 6, 8, 10]
    r = make_a_pile(4)
    assert type(r).__name__ == 'list'
    assert r == [4, 6, 8, 10]


def test_c3_r1():
    # [R1/normal] n ímpar com quantidade de níveis maior, 5 níveis ímpares a partir de 5
    r = make_a_pile(5)
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 9, 11, 13]


def test_c4_r1():
    # [R1/normal] n par com 6 níveis a partir de 6
    r = make_a_pile(6)
    assert type(r).__name__ == 'list'
    assert r == [6, 8, 10, 12, 14, 16]


def test_c5_r1():
    # [R1/normal] n ímpar 7, verifica sequência de ímpares crescentes
    r = make_a_pile(7)
    assert type(r).__name__ == 'list'
    assert r == [7, 9, 11, 13, 15, 17, 19]


def test_c6_r1():
    # [R1/normal] n par 8, verifica sequência de pares crescentes
    r = make_a_pile(8)
    assert type(r).__name__ == 'list'
    assert r == [8, 10, 12, 14, 16, 18, 20, 22]


def test_c7_r1():
    # [R1/normal] n ímpar 9 com várias camadas
    r = make_a_pile(9)
    assert type(r).__name__ == 'list'
    assert r == [9, 11, 13, 15, 17, 19, 21, 23, 25]


def test_c8_r1():
    # [R1/normal] n par 10 com várias camadas
    r = make_a_pile(10)
    assert type(r).__name__ == 'list'
    assert r == [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]


def test_c9_r1():
    # [R1/normal] n ímpar 11, verifica que o primeiro nível é exatamente n
    r = make_a_pile(11)
    assert type(r).__name__ == 'list'
    assert r == [11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]


def test_c10_r1():
    # [R1/normal] n par 12, verifica que o primeiro nível é exatamente n
    r = make_a_pile(12)
    assert type(r).__name__ == 'list'
    assert r == [12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34]


def test_c11_r1():
    # [R1/fronteira] menor entrada positiva n=1 (ímpar): resultado com um único nível [1]
    r = make_a_pile(1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c12_r1():
    # [R1/fronteira] n=2 (menor par positivo): primeiro nível 2 e próximos pares
    r = make_a_pile(2)
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c15_r1():
    # [R1/fronteira] n=13 ímpar em faixa maior
    r = make_a_pile(13)
    assert type(r).__name__ == 'list'
    assert r == [13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37]


def test_c16_r1():
    # [R1/fronteira] n=14 par em faixa maior
    r = make_a_pile(14)
    assert type(r).__name__ == 'list'
    assert r == [14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]


def test_c17_r1():
    # [R1/invalida] n=0 fora do domínio positivo; regras não definem resultado, comportamento indefinido
    r = make_a_pile(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/invalida] n negativo fora do domínio de inteiros positivos
    r = make_a_pile(-3)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/invalida] n do tipo bool, entrada ambígua fora do domínio inteiro positivo
    r = make_a_pile(True)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c22_r1():
    # [R1/normal] n ímpar 15 com muitas camadas, verifica tamanho da lista igual a n
    r = make_a_pile(15)
    assert type(r).__name__ == 'list'
    assert r == [15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43]
