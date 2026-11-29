"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef100_make_a_pile."""

import math

import pytest

from alvo import make_a_pile


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com n ímpar: primeiro nível tem n pedras e os seguintes seguem números ímpares
    r = make_a_pile(3)
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 7]


def test_c2_r1():
    # [R1/normal] n par pequeno: níveis seguem números pares a partir de n
    r = make_a_pile(4)
    assert type(r).__name__ == 'list'
    assert r == [4, 6, 8, 10]


def test_c3_r1():
    # [R1/normal] n ímpar maior: sequência de ímpares consecutivos
    r = make_a_pile(5)
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 9, 11, 13]


def test_c4_r1():
    # [R1/normal] n par maior: sequência de pares consecutivos
    r = make_a_pile(6)
    assert type(r).__name__ == 'list'
    assert r == [6, 8, 10, 12, 14, 16]


def test_c5_r1():
    # [R1/fronteira] menor entrada positiva n=1 gera uma lista com um único nível de 1 pedra
    r = make_a_pile(1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c6_r1():
    # [R1/fronteira] n=2 é o menor par: primeiro nível 2, segundo nível 4
    r = make_a_pile(2)
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c7_r1():
    # [R1/fronteira] n=7 ímpar de tamanho intermediário, verifica a lista com sete níveis
    r = make_a_pile(7)
    assert type(r).__name__ == 'list'
    assert r == [7, 9, 11, 13, 15, 17, 19]


def test_c8_r1():
    # [R1/normal] n=8 par, verifica a lista com oito níveis de pares consecutivos
    r = make_a_pile(8)
    assert type(r).__name__ == 'list'
    assert r == [8, 10, 12, 14, 16, 18, 20, 22]


def test_c9_r1():
    # [R1/normal] n=9 ímpar, verifica que o número de níveis é igual a n
    r = make_a_pile(9)
    assert type(r).__name__ == 'list'
    assert r == [9, 11, 13, 15, 17, 19, 21, 23, 25]


def test_c10_r1():
    # [R1/normal] n=10 par com dez níveis, verifica o último elemento da sequência de pares
    r = make_a_pile(10)
    assert type(r).__name__ == 'list'
    assert r == [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]


def test_c11_r1():
    # [R1/normal] n=11 ímpar, verifica a sequência de ímpares até o último nível
    r = make_a_pile(11)
    assert type(r).__name__ == 'list'
    assert r == [11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]


def test_c12_r1():
    # [R1/normal] n=12 par, verifica pares consecutivos com entrada de tamanho médio
    r = make_a_pile(12)
    assert type(r).__name__ == 'list'
    assert r == [12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34]


def test_c13_r1():
    # [R1/normal] n=15 ímpar, verifica que cada nível é o próximo ímpar do anterior
    r = make_a_pile(15)
    assert type(r).__name__ == 'list'
    assert r == [15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43]


def test_c14_r1():
    # [R1/normal] n=16 par, verifica que cada nível é o próximo par do anterior
    r = make_a_pile(16)
    assert type(r).__name__ == 'list'
    assert r == [16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46]


def test_c15_r1():
    # [R1/fronteira] n=20 par, teste de limite superior pequeno com lista longa
    r = make_a_pile(20)
    assert type(r).__name__ == 'list'
    assert r == [20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58]


def test_c16_r1():
    # [R1/fronteira] n=21 ímpar, teste de limite superior pequeno com lista longa
    r = make_a_pile(21)
    assert type(r).__name__ == 'list'
    assert r == [21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61]


def test_c17_r1():
    # [R1/invalida] n=0 está fora do domínio de inteiros positivos definido pela regra
    r = make_a_pile(0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/invalida] n negativo está fora do domínio de inteiros positivos
    r = make_a_pile(-3)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/normal] n=13 ímpar, confirma que o tamanho da lista corresponde a n
    r = make_a_pile(13)
    assert type(r).__name__ == 'list'
    assert r == [13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37]


def test_c22_r1():
    # [R1/normal] n=14 par, confirma que o tamanho da lista corresponde a n
    r = make_a_pile(14)
    assert type(r).__name__ == 'list'
    assert r == [14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]
