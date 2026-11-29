"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Um único dígito ímpar retorna ele mesmo
    r = digits(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Um único dígito par retorna 0 (todos os dígitos pares)
    r = digits(4)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 235 -> 3*5 = 15, ignorando o dígito par 2
    r = digits(235)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c4_r1():
    # [R1/normal] Dois dígitos ímpares iguais, produto simples
    r = digits(33)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c5_r1():
    # [R1/normal] Dois dígitos, um par e um ímpar: deve retornar o ímpar
    r = digits(21)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Todos os dígitos ímpares: produto de 1,3,5
    r = digits(135)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c7_r1():
    # [R1/normal] Todos os dígitos pares com mais de um dígito: retorna 0
    r = digits(248)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Mistura de pares e ímpares com um único ímpar e vários pares
    r = digits(2468)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Dígitos ímpares com um zero intermediário (0 é par e não contribui como ímpar)
    r = digits(307)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c10_r1():
    # [R1/normal] Produto envolvendo o dígito 9 e outro ímpar
    r = digits(59)
    assert type(r).__name__ == 'int'
    assert r == 45


def test_c11_r1():
    # [R1/normal] Número com ímpares repetidos e um par no meio: 1,3,1 -> 3
    r = digits(1514)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c12_r1():
    # [R1/normal] Número de três dígitos com dois pares e um ímpar
    r = digits(283)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/fronteira] Limite do dígito 0 isolado: 0 é par, todos os dígitos são pares -> 0
    r = digits(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Limite superior de um dígito: 9 é o maior dígito ímpar
    r = digits(9)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c16_r1():
    # [R1/fronteira] Fronteira entre 1 dígito e 2 dígitos: 10 -> apenas 1 é ímpar
    r = digits(10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Fronteira entre 2 e 3 dígitos: 100 -> apenas 1 é ímpar
    r = digits(100)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Número com todos os dígitos ímpares, contendo 9 no fim
    r = digits(1119)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c20_r1():
    # [R1/fronteira] Número de dígitos ímpares iguais a 1 repetido muitas vezes
    r = digits(11111)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/fronteira] Dígito par 0 entre ímpares: 505 -> 5*5 = 25
    r = digits(505)
    assert type(r).__name__ == 'int'
    assert r == 25


def test_c22_r1():
    # [R1/invalida] Entrada zero à direita com único ímpar 1 em 10 já coberto; aqui zero como entrada única testa ausência de ímpares
    r = digits(20)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/invalida] Entrada inválida: n negativo fora do domínio positivo; as regras não definem o resultado
    r = digits(-5)
    assert type(r).__name__ == 'int'
    assert r == 5
