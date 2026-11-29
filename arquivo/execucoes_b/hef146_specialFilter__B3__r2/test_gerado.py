"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: [15, -73, 14, -15] deve retornar 1 (apenas 15 é >10 com primeiro e último dígitos ímpares)
    r = specialFilter([15, -73, 14, -15])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: [33, -2, -3, 45, 21, 109] deve retornar 2
    r = specialFilter([33, -2, -3, 45, 21, 109])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar 0
    r = specialFilter([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Número com primeiro e último dígitos ímpares e maior que 10 (11)
    r = specialFilter([11])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/fronteira] Valor exatamente igual a 10 não é maior que 10, deve ser excluído
    r = specialFilter([10])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Valor 11 é o menor maior que 10 com dígitos ímpares nas pontas
    r = specialFilter([11, 10])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Primeiro dígito par invalida o número (12 não conta)
    r = specialFilter([12])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Último dígito par invalida o número (13 conta, 14 não)
    r = specialFilter([13, 14])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] Número com um único dígito ímpar maior que 10 não existe; 9 não é maior que 10
    r = specialFilter([9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Número de três dígitos com pontas ímpares (101) é contado
    r = specialFilter([101])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Número de três dígitos com último dígito par (102) não é contado
    r = specialFilter([102])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/normal] Número negativo: o sinal não altera os dígitos; -13 (pontas 1 e 3, maior que 10 em módulo) deve ser contado conforme exemplo -73
    r = specialFilter([-13])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Negativo com dígito par na ponta não é contado (-12)
    r = specialFilter([-12])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] Todos os elementos válidos: lista de números que atendem às regras
    r = specialFilter([11, 13, 15, 17, 19])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c15_r1():
    # [R1/normal] Nenhum elemento válido: lista sem números que atendem às regras
    r = specialFilter([2, 4, 6, 8, 10])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] Número ímpar de dígitos com pontas ímpares e valor grande (919)
    r = specialFilter([919])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/normal] Repetição do mesmo elemento deve ser contada cada vez (15, 15)
    r = specialFilter([15, 15])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/normal] Mistura de positivos e negativos válidos e inválidos
    r = specialFilter([-35, 35, -36, 37])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/fronteira] Número 1 ímpar nas pontas mas menor que 10 não conta
    r = specialFilter([1, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Número com dígito de meio par mas pontas ímpares (151) deve ser contado
    r = specialFilter([151])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Número 99 com pontas ímpares e maior que 10
    r = specialFilter([99])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/normal] Número 90 tem último dígito par e não deve ser contado
    r = specialFilter([90])
    assert type(r).__name__ == 'int'
    assert r == 0
