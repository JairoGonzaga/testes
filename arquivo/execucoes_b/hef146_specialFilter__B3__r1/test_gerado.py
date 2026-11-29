"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: [15, -73, 14, -15] deve retornar 1
    r = specialFilter([15, -73, 14, -15])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: [33, -2, -3, 45, 21, 109] deve retornar 2
    r = specialFilter([33, -2, -3, 45, 21, 109])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar 0
    r = specialFilter([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Um único elemento válido (11: >10, primeiro e último dígito ímpares)
    r = specialFilter([11])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Lista sem nenhum elemento que satisfaça as condições
    r = specialFilter([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Valor 10 não é maior que 10, deve ser excluído
    r = specialFilter([10])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] Valor 9 tem dígitos ímpares mas não é maior que 10
    r = specialFilter([9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] Valor 12 é maior que 10 mas primeiro dígito 1 é ímpar e último 2 é par, deve ser excluído
    r = specialFilter([12])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Valor 21 é maior que 10, primeiro dígito 2 é par, deve ser excluído
    r = specialFilter([21])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Número negativo com dígitos válidos: -13 (módulo 13, dígitos 1 e 3 ímpares, mas valor negativo não é maior que 10)
    r = specialFilter([-13])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/normal] Número negativo grande: -135 não é maior que 10, deve ser excluído
    r = specialFilter([-135])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Números de um dígito ímpar grandes são excluídos por não serem maiores que 10
    r = specialFilter([3, 5, 7, 9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] Número com dígitos iguais ímpares 33 (>10, pontas ímpares) conta
    r = specialFilter([33])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/normal] Número 99 (>10, pontas 9 e 9 ímpares) conta
    r = specialFilter([99])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Número 100 tem último dígito par (0), deve ser excluído
    r = specialFilter([100])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Número 101 (>10, pontas 1 e 1 ímpares) conta
    r = specialFilter([101])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] Mistura de válidos e inválidos: [11, 12, 13, 14, 15] deve contar 11, 13, 15
    r = specialFilter([11, 12, 13, 14, 15])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/normal] Números repetidos contam cada ocorrência: [11, 11, 11]
    r = specialFilter([11, 11, 11])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c20_r1():
    # [R1/normal] Número negativo cujo módulo satisfaz as condições mas valor não é maior que 10: [-11, -33]
    r = specialFilter([-11, -33])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/fronteira] Número 19 (>10, primeiro 1 ímpar, último 9 ímpar) conta
    r = specialFilter([19])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/fronteira] Número 91 (>10, primeiro 9 ímpar, último 1 ímpar) conta
    r = specialFilter([91])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c23_r1():
    # [R1/normal] Lista com zero, que não é maior que 10
    r = specialFilter([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c25_r1():
    # [R1/normal] Lista mista com valores grandes e pequenos: [1, 13, 2, 35, 7]
    r = specialFilter([1, 13, 2, 35, 7])
    assert type(r).__name__ == 'int'
    assert r == 2
