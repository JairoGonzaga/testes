"""Testes gerados pela condição B (agente) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: um único dígito ímpar retorna o próprio dígito
    assert digits(1) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: único dígito par retorna 0 (todos os dígitos são pares)
    assert digits(4) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: produto dos dígitos ímpares de 235 (3*5=15, ignorando o 2)
    assert digits(235) == 15


def test_c4_r1():
    # [R1/normal] Todos os dígitos ímpares: produto de 135 = 1*3*5
    assert digits(135) == 15


def test_c5_r1():
    # [R1/normal] Todos os dígitos pares com vários dígitos retorna 0
    assert digits(2468) == 0


def test_c6_r1():
    # [R1/normal] Dígitos ímpares repetidos: 1111 produz 1
    assert digits(1111) == 1


def test_c7_r1():
    # [R1/normal] Misto de pares e ímpares, par no início e no fim: 2 3 4 5 6 -> 3*5=15
    assert digits(23456) == 15


def test_c8_r1():
    # [R1/normal] Ímpar 9 é multiplicado corretamente: 97 -> 9*7=63
    assert digits(97) == 63


def test_c9_r1():
    # [R1/fronteira] Menor número positivo válido com dígito ímpar: 3
    assert digits(3) == 3


def test_c10_r1():
    # [R1/fronteira] Menor número positivo válido com dígito par: 2 (todos pares -> 0)
    assert digits(2) == 0


def test_c11_r1():
    # [R1/fronteira] Dígito ímpar 9 isolado (maior dígito ímpar de um dígito)
    assert digits(9) == 9


def test_c12_r1():
    # [R1/fronteira] Número com zeros entre dígitos ímpares: 101 -> 1*1 = 1 (zero é par e não afeta o produto dos ímpares)
    assert digits(101) == 1


def test_c13_r1():
    # [R1/fronteira] Número grande com todos os dígitos ímpares e produto acima de 32 bits
    assert digits(99999999) == 9**8
