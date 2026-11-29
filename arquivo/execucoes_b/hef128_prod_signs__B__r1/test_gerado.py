"""Testes gerados pela condição B (agente) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: magnitudes somadas multiplicadas pelo produto dos sinais (1, -1, 0). Array com um negativo resulta em -9.
    assert prod_signs([1, 2, 2, -4]) == -9


def test_c2_r1():
    # [R1/normal] Array contendo zero: o produto dos sinais é 0, portanto o retorno é 0 (exemplo da docstring).
    assert prod_signs([0, 1]) == 0


def test_c3_r1():
    # [R1/normal] Array vazio retorna None, conforme a nota da regra.
    assert prod_signs([]) == None


def test_c4_r1():
    # [R1/normal] Todos os elementos positivos: produto dos sinais é 1, retorno é a soma das magnitudes.
    assert prod_signs([1, 2, 3]) == 6


def test_c5_r1():
    # [R1/normal] Dois negativos: produto dos sinais é 1 (número par de negativos), retorno é a soma positiva das magnitudes.
    assert prod_signs([-1, -2, 3]) == 6


def test_c6_r1():
    # [R1/normal] Três negativos: produto dos sinais é -1, retorno é a soma das magnitudes negada.
    assert prod_signs([-1, -2, -3]) == -6


def test_c7_r1():
    # [R1/fronteira] Um único elemento positivo: sinal 1, retorno igual à própria magnitude.
    assert prod_signs([5]) == 5


def test_c8_r1():
    # [R1/fronteira] Um único elemento negativo: sinal -1, retorno é o negativo da magnitude.
    assert prod_signs([-5]) == -5


def test_c9_r1():
    # [R1/fronteira] Um único zero: produto dos sinais é 0, retorno é 0.
    assert prod_signs([0]) == 0


def test_c10_r1():
    # [R1/fronteira] Zero combinado com negativos ainda anula o produto dos sinais, retorno 0.
    assert prod_signs([-3, 0, -4]) == 0
