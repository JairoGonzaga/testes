"""Testes gerados pela condição B2 (agente v2) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: apenas 15 é >10 com primeiro e último dígitos ímpares (1 e 5); -73 tem último dígito 3 e primeiro 7, mas -73 é negativo e |−73|=73>10 com 7 e 3 ímpares, portanto também conta?
    assert specialFilter([15, -73, 14, -15]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 33 e 45 e 21 não... resultado esperado 2
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_c3_r1():
    # [R1/normal] Lista vazia não possui elementos a contar
    assert specialFilter([]) == 0


def test_c4_r1():
    # [R1/normal] Um único elemento >10 com primeiro e último dígitos ímpares (11)
    assert specialFilter([11]) == 1


def test_c5_r1():
    # [R1/normal] Número com primeiro e último dígitos ímpares mas valor <=10 não conta (3)
    assert specialFilter([3]) == 0


def test_c6_r1():
    # [R1/normal] Número >10 com último dígito par não conta (13? não; usar 12 com primeiro 1 par no último)
    assert specialFilter([12]) == 0


def test_c7_r1():
    # [R1/normal] Número >10 com primeiro dígito par não conta (21 tem 2 e 1; usar 24)
    assert specialFilter([24]) == 0


def test_c8_r1():
    # [R1/fronteira] Valor exatamente 10 não é maior que 10
    assert specialFilter([10]) == 0


def test_c9_r1():
    # [R1/fronteira] Valor 11 é o menor inteiro >10 com dígitos ímpares nas extremidades
    assert specialFilter([11]) == 1


def test_c10_r1():
    # [R1/normal] Número de um dígito maior que 10 não existe; 9 não conta mesmo com dígitos ímpares
    assert specialFilter([9, 7, 5]) == 0


def test_c11_r1():
    # [R1/normal] Vários números válidos: 15, 33, 99 (todos >10, primeiro e último ímpares)
    assert specialFilter([15, 33, 99]) == 3


def test_c12_r1():
    # [R1/normal] Número com dígitos ímpares e valor grande: 1997 (primeiro 1, último 7)
    assert specialFilter([1997]) == 1


def test_c13_r1():
    # [R1/normal] Número com 0 no meio mas extremidades ímpares: 105 (primeiro 1, último 5)
    assert specialFilter([105]) == 1


def test_c14_r1():
    # [R1/normal] Número negativo: -15 tem |valor|=15>10 e dígitos 1 e 5 ímpares, conta conforme exemplo
    assert specialFilter([-15]) == 1


def test_c15_r1():
    # [R1/normal] Negativo com valor absoluto <=10 não conta: -3
    assert specialFilter([-3]) == 0


def test_c16_r1():
    # [R1/normal] Zero não é >10
    assert specialFilter([0]) == 0


def test_c17_r1():
    # [R1/normal] Mistura de válidos e inválidos: 17 válido, 18 inválido (último par), 22 inválido (primeiro par), 35 válido
    assert specialFilter([17, 18, 22, 35]) == 2


def test_c18_r1():
    # [R1/normal] Todos os elementos repetidos contam separadamente: 11, 11, 11
    assert specialFilter([11, 11, 11]) == 3


def test_c19_r1():
    # [R1/fronteira] Número com dígitos ímpares extremos 9 e 9 com valor 99 é válido
    assert specialFilter([99]) == 1


def test_c20_r1():
    # [R1/fronteira] Número 101 com primeiro e último ímpares e >10 é válido
    assert specialFilter([101]) == 1


def test_c21_r1():
    # [R1/invalida] Entrada não-lista (inteiro) não é um array de números
    with pytest.raises(TypeError):
        specialFilter(15)
