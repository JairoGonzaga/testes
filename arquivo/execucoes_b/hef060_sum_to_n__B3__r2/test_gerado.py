"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef060_sum_to_n."""

import math

import pytest

from alvo import sum_to_n


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 30
    r = sum_to_n(30)
    assert type(r).__name__ == 'int'
    assert r == 465


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 100
    r = sum_to_n(100)
    assert type(r).__name__ == 'int'
    assert r == 5050


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 5
    r = sum_to_n(5)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: soma de 1 a 10
    r = sum_to_n(10)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c5_r1():
    # [R1/fronteira] Menor valor exemplificado: n=1 (soma de um único termo)
    r = sum_to_n(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] n=2, menor caso com mais de um termo
    r = sum_to_n(2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/fronteira] n=3, primeiro valor ímpar após o limite inferior
    r = sum_to_n(3)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c8_r1():
    # [R1/normal] n=4, valor pequeno par
    r = sum_to_n(4)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c9_r1():
    # [R1/normal] n=6, valor pequeno par adicional
    r = sum_to_n(6)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c10_r1():
    # [R1/normal] n=7, valor pequeno ímpar
    r = sum_to_n(7)
    assert type(r).__name__ == 'int'
    assert r == 28


def test_c11_r1():
    # [R1/normal] n=8, valor pequeno par
    r = sum_to_n(8)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c12_r1():
    # [R1/normal] n=9, valor pequeno ímpar
    r = sum_to_n(9)
    assert type(r).__name__ == 'int'
    assert r == 45


def test_c13_r1():
    # [R1/normal] n=11, logo acima do exemplo n=10
    r = sum_to_n(11)
    assert type(r).__name__ == 'int'
    assert r == 66


def test_c14_r1():
    # [R1/normal] n=12, valor pequeno par
    r = sum_to_n(12)
    assert type(r).__name__ == 'int'
    assert r == 78


def test_c15_r1():
    # [R1/normal] n=15, valor intermediário ímpar
    r = sum_to_n(15)
    assert type(r).__name__ == 'int'
    assert r == 120


def test_c16_r1():
    # [R1/normal] n=20, valor intermediário par
    r = sum_to_n(20)
    assert type(r).__name__ == 'int'
    assert r == 210


def test_c17_r1():
    # [R1/normal] n=29, valor logo abaixo do exemplo n=30
    r = sum_to_n(29)
    assert type(r).__name__ == 'int'
    assert r == 435


def test_c18_r1():
    # [R1/normal] n=31, valor logo acima do exemplo n=30
    r = sum_to_n(31)
    assert type(r).__name__ == 'int'
    assert r == 496


def test_c19_r1():
    # [R1/normal] n=50, valor intermediário par
    r = sum_to_n(50)
    assert type(r).__name__ == 'int'
    assert r == 1275


def test_c20_r1():
    # [R1/normal] n=99, valor logo abaixo do exemplo n=100
    r = sum_to_n(99)
    assert type(r).__name__ == 'int'
    assert r == 4950


def test_c21_r1():
    # [R1/normal] n=101, valor logo acima do exemplo n=100
    r = sum_to_n(101)
    assert type(r).__name__ == 'int'
    assert r == 5151


def test_c22_r1():
    # [R1/normal] n=0, limite inferior fora dos exemplos (soma vazia)
    r = sum_to_n(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/invalida] n negativo, fora do domínio descrito (sem regra sobre o resultado)
    r = sum_to_n(-1)
    assert type(r).__name__ == 'int'
    assert r == 0
