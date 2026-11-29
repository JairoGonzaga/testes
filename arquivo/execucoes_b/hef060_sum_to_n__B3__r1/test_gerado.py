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
    # [R1/fronteira] Menor valor de n exemplificado: n=1 (soma é 1)
    r = sum_to_n(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] n=2, primeiro caso com mais de uma parcela
    r = sum_to_n(2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/fronteira] n=3, menor valor ímpar com mais de duas parcelas
    r = sum_to_n(3)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c8_r1():
    # [R1/fronteira] n=4, valor logo acima da fronteira inferior
    r = sum_to_n(4)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c9_r1():
    # [R1/normal] n=6, valor pequeno par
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
    # [R1/normal] n=11, valor de dois dígitos
    r = sum_to_n(11)
    assert type(r).__name__ == 'int'
    assert r == 66


def test_c14_r1():
    # [R1/normal] n=12, valor de dois dígitos par
    r = sum_to_n(12)
    assert type(r).__name__ == 'int'
    assert r == 78


def test_c15_r1():
    # [R1/normal] n=15, valor intermediário
    r = sum_to_n(15)
    assert type(r).__name__ == 'int'
    assert r == 120


def test_c16_r1():
    # [R1/normal] n=20, valor intermediário par
    r = sum_to_n(20)
    assert type(r).__name__ == 'int'
    assert r == 210


def test_c17_r1():
    # [R1/normal] n=25, valor intermediário ímpar
    r = sum_to_n(25)
    assert type(r).__name__ == 'int'
    assert r == 325


def test_c18_r1():
    # [R1/normal] n=50, valor intermediário par
    r = sum_to_n(50)
    assert type(r).__name__ == 'int'
    assert r == 1275


def test_c19_r1():
    # [R1/normal] n=99, valor próximo ao limite de 100
    r = sum_to_n(99)
    assert type(r).__name__ == 'int'
    assert r == 4950


def test_c20_r1():
    # [R1/fronteira] n=101, valor logo acima do exemplo de 100
    r = sum_to_n(101)
    assert type(r).__name__ == 'int'
    assert r == 5151


def test_c21_r1():
    # [R1/normal] n=200, valor maior que os exemplos
    r = sum_to_n(200)
    assert type(r).__name__ == 'int'
    assert r == 20100


def test_c22_r1():
    # [R1/normal] n=1000, valor grande mas simples de conferir
    r = sum_to_n(1000)
    assert type(r).__name__ == 'int'
    assert r == 500500


def test_c23_r1():
    # [R1/invalida] n=0, fora do domínio de inteiros positivos (regras não definem o resultado; caso mantido apenas como entrada de borda inválida)
    r = sum_to_n(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c24_r1():
    # [R1/invalida] n negativo, fora do domínio descrito pela docstring
    r = sum_to_n(-5)
    assert type(r).__name__ == 'int'
    assert r == 10
