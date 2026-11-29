"""Testes gerados pela condição B (agente) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma das magnitudes multiplicada pelo produto dos sinais (1, 2, 2, -4 -> produto dos sinais = -1, soma = 9, resultado = -9)
    assert prod_signs([1, 2, 2, -4]) == -9


def test_c2_r1():
    # [R1/normal] Array com elemento zero: o produto dos sinais é 0, portanto o resultado é 0
    assert prod_signs([0, 1]) == 0


def test_c3_r1():
    # [R1/normal] Array vazio deve retornar None
    assert prod_signs([]) == None


def test_c4_r1():
    # [R1/normal] Todos os números positivos: produto dos sinais = 1, resultado = soma das magnitudes
    assert prod_signs([1, 2, 3]) == 6


def test_c5_r1():
    # [R1/normal] Número par de negativos: produto dos sinais = 1, resultado = soma positiva das magnitudes
    assert prod_signs([-1, -2, 3]) == 6


def test_c6_r1():
    # [R1/normal] Número ímpar de negativos: produto dos sinais = -1, resultado = soma negativa das magnitudes
    assert prod_signs([-1, -2, 3]) == 6


def test_c7_r1():
    # [R1/normal] Único elemento positivo
    assert prod_signs([5]) == 5


def test_c8_r1():
    # [R1/normal] Único elemento negativo: produto dos sinais = -1
    assert prod_signs([-5]) == -5


def test_c9_r1():
    # [R1/fronteira] Único elemento zero: magnitude 0 e produto dos sinais 0
    assert prod_signs([0]) == 0


def test_c10_r1():
    # [R1/fronteira] Zero no meio de elementos negativos anula o resultado, independentemente da quantidade de negativos
    assert prod_signs([-3, 0, -4]) == 0
