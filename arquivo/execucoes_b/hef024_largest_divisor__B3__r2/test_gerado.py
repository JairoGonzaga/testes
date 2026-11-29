"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef024_largest_divisor."""

import math

import pytest

from alvo import largest_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 15 tem divisores próprios 1,3,5; maior é 5
    r = largest_divisor(15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c2_r1():
    # [R1/normal] Número par pequeno: maior divisor próprio de 10 é 5
    r = largest_divisor(10)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/normal] Potência de 2: maior divisor próprio de 8 é 4
    r = largest_divisor(8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] Quadrado perfeito: maior divisor próprio de 9 é 3
    r = largest_divisor(9)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] Número composto com dois fatores primos distintos: 12 -> 6
    r = largest_divisor(12)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c6_r1():
    # [R1/normal] Número 20: divisores próprios incluem 10, que é o maior
    r = largest_divisor(20)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c7_r1():
    # [R1/normal] Número 21: maior divisor próprio é 7
    r = largest_divisor(21)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c8_r1():
    # [R1/normal] Número 100: maior divisor próprio é 50
    r = largest_divisor(100)
    assert type(r).__name__ == 'int'
    assert r == 50


def test_c9_r1():
    # [R1/normal] Número primo pequeno 7: único divisor próprio é 1
    r = largest_divisor(7)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/normal] Primo 13: maior divisor menor que n é 1
    r = largest_divisor(13)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Menor entrada válida n=2: único divisor próprio é 1
    r = largest_divisor(2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] n=3, menor primo ímpar: resultado 1
    r = largest_divisor(3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] n=4, primeiro composto: resultado 2
    r = largest_divisor(4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] n=6: menor número com dois fatores primos distintos, resultado 3
    r = largest_divisor(6)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c15_r1():
    # [R1/fronteira] n=49, quadrado de primo: resultado 7
    r = largest_divisor(49)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c16_r1():
    # [R1/fronteira] n=50, logo acima do quadrado de primo: resultado 25
    r = largest_divisor(50)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c17_r1():
    # [R1/fronteira] n=48, potência composta de dois fatores: resultado 24
    r = largest_divisor(48)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c18_r1():
    # [R1/invalida] n=1: não há divisor próprio positivo definido pela regra; entrada fora do domínio
    r = largest_divisor(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/invalida] n=0: entrada fora do domínio (zero não possui maior divisor menor que ele definido)
    r = largest_divisor(0)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/invalida] n negativo: entrada fora do domínio dos inteiros positivos
    r = largest_divisor(-15)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Passagem do argumento por keyword: mesmo caso do exemplo
    r = largest_divisor(n=15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c22_r1():
    # [R1/normal] Número 30: divisores próprios incluem 15, que é o maior
    r = largest_divisor(30)
    assert type(r).__name__ == 'int'
    assert r == 15
