"""Testes gerados pela condição B (agente) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: apenas 15 satisfaz (>10, primeiro e último dígitos ímpares); -73 tem dígitos 7 e 3 ímpares mas é negativo e aqui o valor absoluto 73 >10 com dígitos ímpares conta; 14 e -15 não
    assert specialFilter([15, -73, 14, -15]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 33 e 21 e 109 são contados conforme o exemplo, 45 não (último dígito par), resultado 2
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_c3_r1():
    # [R1/fronteira] Número exatamente igual a 10 não é maior que 10, logo não conta
    assert specialFilter([10]) == 0


def test_c4_r1():
    # [R1/fronteira] Número 11 é maior que 10 e tem primeiro e último dígitos ímpares (1 e 1), deve contar
    assert specialFilter([11]) == 1


def test_c5_r1():
    # [R1/fronteira] Número 9 é ímpar mas não é maior que 10, não conta
    assert specialFilter([9]) == 0


def test_c6_r1():
    # [R1/normal] Número de um dígito ímpar acima de 10 não existe; lista vazia retorna 0
    assert specialFilter([]) == 0


def test_c7_r1():
    # [R1/normal] Número com primeiro dígito par e último ímpar não conta (ex.: 21 tem primeiro dígito 2 par)
    assert specialFilter([21]) == 0


def test_c8_r1():
    # [R1/normal] Número com primeiro dígito ímpar e último par não conta (ex.: 12 e 30)
    assert specialFilter([12, 30]) == 0


def test_c9_r1():
    # [R1/normal] Número negativo com dígitos extremos ímpares e valor absoluto >10 conta (ex.: -73 cujo módulo 73 tem 7 e 3 ímpares)
    assert specialFilter([-73]) == 1


def test_c10_r1():
    # [R1/normal] Lista somente com elementos que não satisfazem a condição retorna 0
    assert specialFilter([2, 4, 6, 8, 10, -4]) == 0
