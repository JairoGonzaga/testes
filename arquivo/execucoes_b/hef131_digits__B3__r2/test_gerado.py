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
    # [R1/normal] Exemplo da docstring: 235 -> 3*5=15, ignorando o par 2
    r = digits(235)
    assert type(r).__name__ == 'int'
    assert r == 15


def test_c4_r1():
    # [R1/normal] Dois dígitos ímpares iguais, produto simples
    r = digits(33)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c5_r1():
    # [R1/normal] Todos os dígitos pares com número de dois dígitos retorna 0
    r = digits(24)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Dígitos ímpares intercalados com pares
    r = digits(1357)
    assert type(r).__name__ == 'int'
    assert r == 105


def test_c7_r1():
    # [R1/normal] Ímpares mistos com zero: zero é par e não entra no produto
    r = digits(103)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Par no início e no fim, ímpares no meio
    r = digits(2593)
    assert type(r).__name__ == 'int'
    assert r == 135


def test_c9_r1():
    # [R1/normal] Produto de três ímpares repetidos
    r = digits(999)
    assert type(r).__name__ == 'int'
    assert r == 729


def test_c10_r1():
    # [R1/normal] Número com 1 ímpar seguido de pares retorna o ímpar
    r = digits(208)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Entrada 2: menor par positivo, todos pares -> 0
    r = digits(2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Entrada 9: maior dígito ímpar de um dígito
    r = digits(9)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c14_r1():
    # [R1/fronteira] Entrada 10: primeiro número com dois dígitos, 1 ímpar e 0 par -> 1
    r = digits(10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Entrada 11: limite entre um e dois dígitos, dois ímpares -> 1
    r = digits(11)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Entrada 99: maior número de dois dígitos, ambos ímpares
    r = digits(99)
    assert type(r).__name__ == 'int'
    assert r == 81


def test_c17_r1():
    # [R1/fronteira] Entrada 100: limite de três dígitos com zeros pares
    r = digits(100)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Entrada 101: primeiro três dígitos com dois ímpares externos
    r = digits(101)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/fronteira] Entrada 1000: limite com um ímpar e zeros pares
    r = digits(1000)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/fronteira] Entrada 1001: dois ímpares externos e zeros no meio
    r = digits(1001)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/invalida] Zero não é inteiro positivo; regras não definem seu resultado, entrada fora do domínio
    r = digits(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/invalida] Número negativo fora do domínio de inteiros positivos
    r = digits(-5)
    assert type(r).__name__ == 'int'
    assert r == 5
