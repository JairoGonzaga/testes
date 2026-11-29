"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Único dígito ímpar retorna ele mesmo
    r = digits(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Único dígito par retorna 0 (todos os dígitos pares)
    r = digits(4)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 235 -> 2*3*5 ignorando o par = 15
    r = digits(235)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c4_r1():
    # [R1/normal] Dois dígitos ímpares: produto 3*5
    r = digits(35)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c5_r1():
    # [R1/normal] Dígitos ímpares repetidos: produto 3*3*3
    r = digits(333)
    assert type(r).__name__ == 'int'
    assert r == 27


def test_c6_r1():
    # [R1/normal] Somente dígitos pares em número com vários dígitos retorna 0
    r = digits(246)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Par no início e ímpares depois: ignora o par
    r = digits(29)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c8_r1():
    # [R1/normal] Par no final, ímpares antes: ignora o par
    r = digits(53)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c9_r1():
    # [R1/normal] Dígito 9 ímpar combinado com 1: produto 9
    r = digits(91)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c10_r1():
    # [R1/normal] Zero é par: número 10 tem único ímpar 1
    r = digits(10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/normal] Zero é par: 105 -> 1*5 = 5
    r = digits(105)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c12_r1():
    # [R1/normal] Número com vários dígitos pares e um ímpar
    r = digits(8642)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Todos ímpares em número longo: 1*3*5*7
    r = digits(1357)
    assert type(r).__name__ == 'int'
    assert r == 105


def test_c14_r1():
    # [R1/fronteira] Menor entrada positiva com dígito ímpar (limite inferior)
    r = digits(3)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c15_r1():
    # [R1/fronteira] Entrada 2 é o menor par positivo: resultado 0
    r = digits(2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Entrada 10 (fronteira de dezena) com zero par
    r = digits(11)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Entrada 99 com dois ímpares no limite superior de dígito
    r = digits(99)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c18_r1():
    # [R1/fronteira] Entrada 100: zeros pares, único ímpar é 1
    r = digits(100)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/fronteira] Entrada 1000 com zeros pares e 1 ímpar
    r = digits(1000)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/fronteira] Entrada 20 (dezena par) retorna 0
    r = digits(20)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/fronteira] Entrada 7 (ímpar, dígito único máximo do meio)
    r = digits(7)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c22_r1():
    # [R1/invalida] Entrada zero: fora do domínio (inteiro positivo), comportamento não definido nas regras
    r = digits(0)
    assert type(r).__name__ == 'int'
    assert r == 0
