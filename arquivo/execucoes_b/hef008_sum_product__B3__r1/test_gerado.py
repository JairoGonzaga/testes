"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef008_sum_product."""

import math

import pytest

from alvo import sum_product


def test_c1_r1():
    # [R1/normal] Lista vazia: soma deve ser 0 e produto 1 (identidades neutras)
    r = sum_product([])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com quatro inteiros positivos
    r = sum_product([1, 2, 3, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 24)


def test_c3_r1():
    # [R1/normal] Lista com um único elemento: soma e produto são o próprio valor
    r = sum_product([7])
    assert type(r).__name__ == 'tuple'
    assert r == (7, 7)


def test_c4_r1():
    # [R1/normal] Lista com dois elementos positivos pequenos
    r = sum_product([2, 5])
    assert type(r).__name__ == 'tuple'
    assert r == (7, 10)


def test_c5_r1():
    # [R1/normal] Lista apenas com negativos: soma e produto com sinais corretos
    r = sum_product([-1, -2, -3])
    assert type(r).__name__ == 'tuple'
    assert r == (-6, -6)


def test_c6_r1():
    # [R1/normal] Mistura de positivos e negativos
    r = sum_product([-2, 3, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (5, -24)


def test_c7_r1():
    # [R1/normal] Lista com zero: produto deve ser 0 e soma não afetada
    r = sum_product([0, 5, 6])
    assert type(r).__name__ == 'tuple'
    assert r == (11, 0)


def test_c8_r1():
    # [R1/normal] Lista somente com zeros
    r = sum_product([0, 0, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c9_r1():
    # [R1/normal] Elementos repetidos
    r = sum_product([3, 3, 3])
    assert type(r).__name__ == 'tuple'
    assert r == (9, 27)


def test_c10_r1():
    # [R1/normal] Ordem dos elementos não altera soma nem produto
    r = sum_product([4, 1, 3, 2])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 24)


def test_c11_r1():
    # [R1/normal] Lista com o número 1: elemento neutro no produto
    r = sum_product([1, 1, 9])
    assert type(r).__name__ == 'tuple'
    assert r == (11, 9)


def test_c12_r1():
    # [R1/normal] Lista com um único negativo
    r = sum_product([-5])
    assert type(r).__name__ == 'tuple'
    assert r == (-5, -5)


def test_c13_r1():
    # [R1/normal] Produto com número par de negativos resulta positivo
    r = sum_product([-2, -3, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 24)


def test_c15_r1():
    # [R1/fronteira] Soma que se anula exatamente (positivo e seu oposto)
    r = sum_product([5, -5])
    assert type(r).__name__ == 'tuple'
    assert r == (0, -25)


def test_c16_r1():
    # [R1/fronteira] Lista de dois elementos com 0 e 1 (limite inferior de inteiro não nulo)
    r = sum_product([0, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c17_r1():
    # [R1/fronteira] Lista de um único zero: soma 0 e produto 0
    r = sum_product([0])
    assert type(r).__name__ == 'tuple'
    assert r == (0, 0)


def test_c18_r1():
    # [R1/fronteira] Lista de um único 1: soma 1 e produto 1
    r = sum_product([1])
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c19_r1():
    # [R1/fronteira] Lista de um único -1: soma -1 e produto -1
    r = sum_product([-1])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, -1)


def test_c20_r1():
    # [R1/fronteira] Lista com 1 e -1: produto -1, soma 0
    r = sum_product([1, -1])
    assert type(r).__name__ == 'tuple'
    assert r == (0, -1)


def test_c21_r1():
    # [R1/fronteira] Lista longa de uns: soma igual ao tamanho, produto 1
    r = sum_product([1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (10, 1)


def test_c22_r1():
    # [R1/fronteira] Lista de dois negativos (menor caso com produto positivo a partir de negativos)
    r = sum_product([-1, -1])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 1)
