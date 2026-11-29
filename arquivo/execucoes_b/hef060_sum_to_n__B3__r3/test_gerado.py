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
    # [R1/normal] Exemplo da docstring: soma de 1 a 1
    r = sum_to_n(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Soma de 1 a 2
    r = sum_to_n(2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Soma de 1 a 3
    r = sum_to_n(3)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c8_r1():
    # [R1/normal] Soma de 1 a 4
    r = sum_to_n(4)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c9_r1():
    # [R1/normal] Soma de 1 a 6
    r = sum_to_n(6)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c10_r1():
    # [R1/normal] Soma de 1 a 7
    r = sum_to_n(7)
    assert type(r).__name__ == 'int'
    assert r == 28


def test_c11_r1():
    # [R1/normal] Soma de 1 a 8
    r = sum_to_n(8)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c12_r1():
    # [R1/normal] Soma de 1 a 9
    r = sum_to_n(9)
    assert type(r).__name__ == 'int'
    assert r == 45


def test_c13_r1():
    # [R1/normal] Soma de 1 a 12
    r = sum_to_n(12)
    assert type(r).__name__ == 'int'
    assert r == 78


def test_c14_r1():
    # [R1/normal] Soma de 1 a 15
    r = sum_to_n(15)
    assert type(r).__name__ == 'int'
    assert r == 120


def test_c15_r1():
    # [R1/normal] Soma de 1 a 20
    r = sum_to_n(20)
    assert type(r).__name__ == 'int'
    assert r == 210


def test_c16_r1():
    # [R1/normal] Soma de 1 a 50
    r = sum_to_n(50)
    assert type(r).__name__ == 'int'
    assert r == 1275


def test_c17_r1():
    # [R1/fronteira] Limite inferior do domínio positivo: n=1 (já coberto em C5, reforçado com n=0 fora da descrição explícita; aqui usa-se n=0 para verificar fronteira)
    r = sum_to_n(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] Fronteira logo abaixo de 30 e 100: n=99
    r = sum_to_n(99)
    assert type(r).__name__ == 'int'
    assert r == 4950


def test_c20_r1():
    # [R1/fronteira] Fronteira logo acima de 100: n=101
    r = sum_to_n(101)
    assert type(r).__name__ == 'int'
    assert r == 5151


def test_c21_r1():
    # [R1/invalida] Entrada negativa fora do domínio descrito (soma de 1 a n não definida para n<1)
    r = sum_to_n(-1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/invalida] Entrada não inteira (float) fora da assinatura int
    r = sum_to_n(2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)
