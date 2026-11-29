"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma das magnitudes multiplicada pelo produto dos sinais, com um negativo
    r = prod_signs([1, 2, 2, -4])
    assert type(r).__name__ == 'int'
    assert r == -9


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero: produto dos sinais vira 0
    r = prod_signs([0, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar None
    r = prod_signs([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c4_r1():
    # [R1/normal] Um único elemento positivo
    r = prod_signs([5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c5_r1():
    # [R1/normal] Um único elemento negativo
    r = prod_signs([-5])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c6_r1():
    # [R1/normal] Dois positivos: sinal produto +1
    r = prod_signs([2, 3])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] Dois negativos: produto dos sinais +1
    r = prod_signs([-2, -3])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Um negativo entre positivos: produto dos sinais -1
    r = prod_signs([1, -2, 3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c9_r1():
    # [R1/normal] Dois negativos e um positivo: produto dos sinais +1
    r = prod_signs([-1, -2, 3])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c10_r1():
    # [R1/normal] Todos os elementos negativos com quantidade ímpar
    r = prod_signs([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c11_r1():
    # [R1/fronteira] Único zero: soma das magnitudes multiplicada por 0 resulta em 0
    r = prod_signs([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Zeros múltiplos com elementos não nulos resultam em 0
    r = prod_signs([0, 0, 4, -2])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Valor 1 positivo como menor magnitude não nula
    r = prod_signs([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Valor -1 negativo como menor magnitude não nula
    r = prod_signs([-1])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/fronteira] Lista de um elemento zero em posição isolada com outros valores ímpares de sinal
    r = prod_signs([3, 0, -7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] Lista mista com vários positivos e um negativo
    r = prod_signs([10, 20, 30, -5])
    assert type(r).__name__ == 'int'
    assert r == -65


def test_c17_r1():
    # [R1/normal] Negativos de magnitudes diferentes com quantidade par
    r = prod_signs([-4, 2, -6, 1])
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c18_r1():
    # [R1/normal] Valores grandes para verificar soma das magnitudes
    r = prod_signs([100, -200, 300])
    assert type(r).__name__ == 'int'
    assert r == -600


def test_c19_r1():
    # [R1/normal] Zero no início da lista com positivos e negativos
    r = prod_signs([0, -3, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Lista com repetição de valores iguais positivos
    r = prod_signs([7, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c21_r1():
    # [R1/normal] Lista com repetição de valores negativos em quantidade ímpar
    r = prod_signs([-7, -7, -7])
    assert type(r).__name__ == 'int'
    assert r == -21


def test_c22_r1():
    # [R1/invalida] Entrada None: fora do domínio de lista de inteiros, sem comportamento definido nas regras
    r = prod_signs(None)
    assert type(r).__name__ == 'NoneType'
    assert r == None
