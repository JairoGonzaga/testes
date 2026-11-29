"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef138_is_equal_to_sum_even."""

import math

import pytest

from alvo import is_equal_to_sum_even


def test_c1_r1():
    # [R1/normal] n=8 é soma de 4 pares positivos (2+2+2+2): deve ser True (exemplo da docstring)
    r = is_equal_to_sum_even(8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] n=4 é o menor n possível para 4 pares positivos mas não é soma válida pela docstring: deve ser False (exemplo)
    r = is_equal_to_sum_even(4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] n=6 não é soma de 4 pares positivos: deve ser False (exemplo)
    r = is_equal_to_sum_even(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] n=10 = 2+2+2+4: soma de 4 pares positivos: True
    r = is_equal_to_sum_even(10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] n=12 = 2+2+4+4 (ou 2+2+2+6): True
    r = is_equal_to_sum_even(12)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] n=14 = 2+4+4+4: True
    r = is_equal_to_sum_even(14)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] n=16 = 4+4+4+4: True
    r = is_equal_to_sum_even(16)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] n=18 = 2+4+6+6 (soma par de 4 pares): True
    r = is_equal_to_sum_even(18)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] n=20 = 2+6+6+6: True
    r = is_equal_to_sum_even(20)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] n=7 é ímpar, não pode ser soma de pares: False
    r = is_equal_to_sum_even(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] n=9 é ímpar: False
    r = is_equal_to_sum_even(9)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] n=11 é ímpar: False
    r = is_equal_to_sum_even(11)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] n=2 é menor que a soma mínima (8): False
    r = is_equal_to_sum_even(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] n=0 não pode ser soma de 4 pares positivos: False
    r = is_equal_to_sum_even(0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] n=1 é ímpar e menor que o mínimo: False
    r = is_equal_to_sum_even(1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] n=22 = 2+6+6+8: True
    r = is_equal_to_sum_even(22)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] n=100 = 2+2+2+94? usar 24+24+24+28: par ≥8 e representável: True
    r = is_equal_to_sum_even(100)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] n=101 é ímpar grande: False
    r = is_equal_to_sum_even(101)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/invalida] n negativo: fora do domínio, mas não há regra sobre o resultado; caso excluído do oráculo
    r = is_equal_to_sum_even(-8)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/invalida] n não inteiro (float 8.0): entrada fora do domínio definido pela assinatura
    r = is_equal_to_sum_even(8.0)
    assert type(r).__name__ == 'bool'
    assert r == True
