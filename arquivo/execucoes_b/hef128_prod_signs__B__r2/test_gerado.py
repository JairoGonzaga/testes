"""Testes gerados pela condição B (agente) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: magnitudes somadas multiplicadas pelo produto dos sinais (1*2+2+4 = 9, produto dos sinais = -1, resultado -9)
    assert prod_signs([1, 2, 2, -4]) == -9


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com zero: um elemento zero anula o produto dos sinais, resultando em 0
    assert prod_signs([0, 1]) == 0


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar None
    assert prod_signs([]) == None


def test_c4_r1():
    # [R1/normal] Todos os números positivos: produto dos sinais é 1, soma das magnitudes é o resultado
    assert prod_signs([1, 2, 3]) == 6


def test_c5_r1():
    # [R1/normal] Número par de negativos: produto dos sinais é 1, resultado positivo
    assert prod_signs([-1, -2, 3]) == 6


def test_c6_r1():
    # [R1/normal] Número ímpar de negativos: produto dos sinais é -1, resultado negativo
    assert prod_signs([-1, -2, -3]) == -6


def test_c7_r1():
    # [R1/fronteira] Elemento único positivo
    assert prod_signs([5]) == 5


def test_c8_r1():
    # [R1/fronteira] Elemento único negativo: produto dos sinais é -1
    assert prod_signs([-5]) == -5


def test_c9_r1():
    # [R1/fronteira] Elemento único zero: magnitude 0 e sinal 0
    assert prod_signs([0]) == 0


def test_c10_r1():
    # [R1/fronteira] Múltiplos zeros com outros valores: o zero anula o resultado
    assert prod_signs([0, -3, 4, 0]) == 0
