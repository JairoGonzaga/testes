"""Testes gerados pela condição B (agente) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: apenas 15 atende (>10, primeiro e último dígitos ímpares); -73 tem 7 e 3 ímpares mas o número é 73>10 — ver nota; 14 e -15 não atendem
    assert specialFilter([15, -73, 14, -15]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 33 e 45 atendem (>10, extremos ímpares); -2, -3, 21 e 109 não atendem
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_c3_r1():
    # [R1/normal] Lista vazia não tem elementos que atendam à condição
    assert specialFilter([]) == 0


def test_c4_r1():
    # [R1/normal] Número de dois dígitos com primeiro e último ímpares (11) é contado
    assert specialFilter([11]) == 1


def test_c5_r1():
    # [R1/normal] Número de dois dígitos com último dígito par (12) não é contado
    assert specialFilter([12]) == 0


def test_c6_r1():
    # [R1/normal] Número de um dígito não atende a condição de ser maior que 10
    assert specialFilter([7]) == 0


def test_c7_r1():
    # [R1/normal] Número de três dígitos com extremos ímpares (135) é contado
    assert specialFilter([135]) == 1


def test_c8_r1():
    # [R1/normal] Número negativo cujo módulo tem extremos ímpares e é maior que 10 (-19 -> 19) é contado
    assert specialFilter([-19]) == 1


def test_c9_r1():
    # [R1/fronteira] Valor 10 não é maior que 10 e não é contado, mesmo com extremos ímpares ausentes
    assert specialFilter([10]) == 0


def test_c10_r1():
    # [R1/fronteira] Valor 11 é o menor positivo maior que 10 com extremos ímpares e é contado
    assert specialFilter([11]) == 1


def test_c11_r1():
    # [R1/fronteira] Valor 9 tem extremos ímpares mas não é maior que 10, portanto não é contado
    assert specialFilter([9]) == 0


def test_c12_r1():
    # [R1/fronteira] Valor 1 não é maior que 10 e não é contado
    assert specialFilter([1]) == 0


def test_c13_r1():
    # [R1/fronteira] Número 99 tem extremos ímpares e é maior que 10, portanto é contado
    assert specialFilter([99]) == 1


def test_c14_r1():
    # [R1/normal] Lista com elementos repetidos que atendem a condição: cada ocorrência é contada
    assert specialFilter([11, 11, 11]) == 3


def test_c15_r1():
    # [R1/normal] Lista em que nenhum elemento atende a condição retorna zero
    assert specialFilter([2, 4, 6, 8, 10, 20]) == 0


def test_c16_r1():
    # [R1/normal] Lista em que todos os elementos atendem a condição
    assert specialFilter([13, 35, 97]) == 3


def test_c17_r1():
    # [R1/invalida] Entrada None não é uma lista de números e deve gerar erro
    with pytest.raises(TypeError):
        specialFilter(None)
