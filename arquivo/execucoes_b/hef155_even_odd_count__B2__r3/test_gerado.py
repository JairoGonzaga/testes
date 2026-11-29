"""Testes gerados pela condição B2 (agente v2) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem dígitos 1 (ímpar) e 2 (par)
    assert even_odd_count(-12) == (1, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 123 tem 1 par (2) e 2 ímpares (1, 3)
    assert even_odd_count(123) == (1, 2)


def test_c3_r1():
    # [R1/normal] Zero tem um dígito, que é par
    assert even_odd_count(0) == (1, 0)


def test_c4_r1():
    # [R1/normal] Dígito único ímpar
    assert even_odd_count(7) == (0, 1)


def test_c5_r1():
    # [R1/normal] Dígito único par
    assert even_odd_count(8) == (1, 0)


def test_c6_r1():
    # [R1/normal] Somente dígitos pares
    assert even_odd_count(2468) == (4, 0)


def test_c7_r1():
    # [R1/normal] Somente dígitos ímpares
    assert even_odd_count(13579) == (0, 5)


def test_c8_r1():
    # [R1/normal] Negativo com somente dígitos pares: o sinal não é contado como dígito
    assert even_odd_count(-246) == (3, 0)


def test_c9_r1():
    # [R1/normal] Negativo com somente dígitos ímpares
    assert even_odd_count(-135) == (0, 3)


def test_c10_r1():
    # [R1/normal] Número com dígitos repetidos: 1122 tem 2 pares e 2 ímpares
    assert even_odd_count(1122) == (2, 2)


def test_c11_r1():
    # [R1/normal] Número com zeros internos: 1001 tem 2 zeros (pares) e 2 uns (ímpares)
    assert even_odd_count(1001) == (2, 2)


def test_c12_r1():
    # [R1/normal] Número com muitos dígitos misturados
    assert even_odd_count(9876543210) == (5, 5)


def test_c13_r1():
    # [R1/normal] Negativo de dígito único ímpar
    assert even_odd_count(-3) == (0, 1)


def test_c14_r1():
    # [R1/normal] Negativo de dígito único par
    assert even_odd_count(-4) == (1, 0)


def test_c15_r1():
    # [R1/fronteira] Limite inferior de um dígito: 9 é o maior dígito ímpar de um dígito e não tem par
    assert even_odd_count(9) == (0, 1)


def test_c16_r1():
    # [R1/fronteira] Limite de dois dígitos: 10 (o menor número de dois dígitos) tem 1 par e 1 ímpar
    assert even_odd_count(10) == (1, 1)


def test_c17_r1():
    # [R1/fronteira] Limite superior de dois dígitos: 99 tem 0 pares e 2 ímpares
    assert even_odd_count(99) == (0, 2)


def test_c18_r1():
    # [R1/fronteira] Limite de três dígitos: 100 tem 2 pares (0, 0) e 1 ímpar (1)
    assert even_odd_count(100) == (2, 1)


def test_c19_r1():
    # [R1/fronteira] Limite superior de três dígitos: 999 tem 0 pares e 3 ímpares
    assert even_odd_count(999) == (0, 3)


def test_c20_r1():
    # [R1/fronteira] Negativo de um dígito no limite: -9 tem 0 pares e 1 ímpar
    assert even_odd_count(-9) == (0, 1)


def test_c21_r1():
    # [R1/fronteira] Número grande (acima de 10**18) com dígitos conhecidos
    assert even_odd_count(10**30) == (30, 1)


def test_c22_r1():
    # [R1/invalida] Entrada do tipo string não é um inteiro; a regra não define o comportamento, mas espera-se que a função não aceite silenciosamente um tipo que não é inteiro
    with pytest.raises(TypeError):
        even_odd_count('123')


def test_c23_r1():
    # [R1/invalida] Entrada do tipo float não é um inteiro
    with pytest.raises(TypeError):
        even_odd_count(12.5)
