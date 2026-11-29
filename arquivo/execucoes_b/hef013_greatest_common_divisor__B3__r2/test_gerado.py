"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] MDC de números coprimos pequenos (exemplo da docstring)
    r = greatest_common_divisor(3, 5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] MDC de 25 e 15 (exemplo da docstring)
    r = greatest_common_divisor(25, 15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/normal] MDC quando a é múltiplo de b
    r = greatest_common_divisor(12, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] MDC quando b é múltiplo de a (ordem invertida)
    r = greatest_common_divisor(4, 12)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c5_r1():
    # [R1/normal] MDC de dois números iguais
    r = greatest_common_divisor(7, 7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c6_r1():
    # [R1/normal] MDC de pares com fator comum 6
    r = greatest_common_divisor(48, 18)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c7_r1():
    # [R1/normal] MDC de números pares pequenos
    r = greatest_common_divisor(8, 10)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/normal] MDC de primo com composto que não é seu múltiplo
    r = greatest_common_divisor(13, 10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] MDC de quadrados perfeitos pequenos
    r = greatest_common_divisor(9, 27)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c10_r1():
    # [R1/normal] MDC de números consecutivos (sempre 1)
    r = greatest_common_divisor(14, 15)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Limite inferior de números positivos: a = 1
    r = greatest_common_divisor(1, 9)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Limite inferior de números positivos: b = 1
    r = greatest_common_divisor(9, 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Ambos os argumentos iguais a 1
    r = greatest_common_divisor(1, 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Um argumento igual a zero (zero é múltiplo de qualquer inteiro)
    r = greatest_common_divisor(0, 6)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c15_r1():
    # [R1/fronteira] Zero no segundo argumento
    r = greatest_common_divisor(6, 0)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c16_r1():
    # [R1/fronteira] Ambos os argumentos zero
    r = greatest_common_divisor(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Argumentos passados como palavras-chave
    r = greatest_common_divisor(a=25, b=15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c18_r1():
    # [R1/normal] Um argumento negativo: o MDC é sempre não negativo
    r = greatest_common_divisor(-12, 18)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c19_r1():
    # [R1/normal] Ambos os argumentos negativos
    r = greatest_common_divisor(-8, -12)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c20_r1():
    # [R1/fronteira] Limite de sinal: -1 com inteiro positivo
    r = greatest_common_divisor(-1, 7)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Números maiores mas ainda pequenos, com MDC não trivial
    r = greatest_common_divisor(119, 77)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c22_r1():
    # [R1/normal] Potências de 2
    r = greatest_common_divisor(64, 40)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c23_r1():
    # [R1/invalida] Argumento não inteiro (float), fora do domínio int declarado
    r = greatest_common_divisor(4.5, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)
