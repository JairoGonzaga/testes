"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: inteiros coprimos resultam em 1
    r = greatest_common_divisor(3, 5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: MDC de 25 e 15 é 5
    r = greatest_common_divisor(25, 15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/normal] Par com MDC 2 (8 e 12)
    r = greatest_common_divisor(8, 12)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] Par pequeno com MDC 3 (9 e 6)
    r = greatest_common_divisor(9, 6)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] Primeiro argumento múltiplo do segundo (12 e 4)
    r = greatest_common_divisor(12, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] Segundo argumento múltiplo do primeiro (4 e 12)
    r = greatest_common_divisor(4, 12)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] Ordem invertida do par 25/15 (comutatividade)
    r = greatest_common_divisor(15, 25)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Números iguais: MDC é o próprio valor
    r = greatest_common_divisor(7, 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c9_r1():
    # [R1/normal] Par com MDC 6 (18 e 24)
    r = greatest_common_divisor(18, 24)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c10_r1():
    # [R1/normal] Par pequeno com MDC 4 (20 e 8)
    r = greatest_common_divisor(20, 8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] Par com MDC 5 (10 e 15)
    r = greatest_common_divisor(10, 15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c12_r1():
    # [R1/normal] Par pequeno coprimo (2 e 9)
    r = greatest_common_divisor(2, 9)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Um dos argumentos é 1 (MDC deve ser 1)
    r = greatest_common_divisor(1, 9)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Segundo argumento é 1 (MDC deve ser 1)
    r = greatest_common_divisor(9, 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Ambos os argumentos são 1
    r = greatest_common_divisor(1, 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Zero como primeiro argumento (MDC de 0 e n é n)
    r = greatest_common_divisor(0, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c17_r1():
    # [R1/fronteira] Zero como segundo argumento (MDC de n e 0 é n)
    r = greatest_common_divisor(5, 0)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c18_r1():
    # [R1/fronteira] Ambos zero
    r = greatest_common_divisor(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] Negativo com positivo (MDC não negativo esperado pela convenção)
    r = greatest_common_divisor(-12, 8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c20_r1():
    # [R1/fronteira] Ambos negativos
    r = greatest_common_divisor(-12, -8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c21_r1():
    # [R1/fronteira] Segundo negativo com primeiro positivo
    r = greatest_common_divisor(12, -8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c22_r1():
    # [R1/invalida] Argumento float não inteiro (fora do domínio int)
    r = greatest_common_divisor(3.5, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c25_r1():
    # [R1/normal] Passagem dos argumentos por keyword
    r = greatest_common_divisor(a=25, b=15)
    assert type(r).__name__ == 'int'
    assert r == 5
