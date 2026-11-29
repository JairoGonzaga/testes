"""Testes gerados pela condição B (agente) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Inteiro de um único dígito ímpar retorna o próprio dígito como produto
    assert digits(1) == 1


def test_c2_r1():
    # [R1/normal] Inteiro de um único dígito par retorna 0 pois não há dígitos ímpares
    assert digits(4) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: produto dos dígitos ímpares 2,3,5 é 15, ignorando o dígito par 2
    assert digits(235) == 15


def test_c4_r1():
    # [R1/normal] Todos os dígitos ímpares: produto 1*3*5 = 15
    assert digits(135) == 15


def test_c5_r1():
    # [R1/normal] Todos os dígitos pares retornam 0
    assert digits(2468) == 0


def test_c6_r1():
    # [R1/normal] Dígitos ímpares repetidos são multiplicados: 3*3*3 = 27
    assert digits(333) == 27


def test_c7_r1():
    # [R1/normal] Dígito 1 é ímpar e neutro na multiplicação; 1*9 = 9
    assert digits(19) == 9


def test_c8_r1():
    # [R1/normal] Zero à esquerda não existe; número com dígito par 0 no meio retorna 0 se não houver ímpar, e 0 é par, então 105 tem 1 e 5 ímpares: 5
    assert digits(105) == 5


def test_c9_r1():
    # [R1/fronteira] Número com dígitos ímpares e pares misturados onde o produto ímpar resulta em valor composto: 7 e 9 e 0 e 2 produzem 63
    assert digits(7092) == 63


def test_c10_r1():
    # [R1/fronteira] Inteiro grande com todos os dígitos ímpares, verificando que o produto não sofre overflow
    assert digits(11111111111111111111) == 1


def test_c11_r1():
    # [R1/fronteira] Inteiro grande composto apenas de dígitos ímpares 9: produto 9^20
    assert digits(int('9'*20)) == 9**20


def test_c12_r1():
    # [R1/fronteira] Inteiro grande com um único dígito par no fim retorna 0
    assert digits(int('1'*25 + '0')) == 0
