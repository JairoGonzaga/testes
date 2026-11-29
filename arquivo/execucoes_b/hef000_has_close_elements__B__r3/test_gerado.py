"""Testes gerados pela condição B (agente) para hef000_has_close_elements."""

import math

import pytest

from alvo import has_close_elements


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: nenhum par de números está mais próximo que o limiar, deve retornar False
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) == False


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: existe um par (2.8 e 3.0) mais próximo que o limiar, deve retornar True
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) == True


def test_c3_r1():
    # [R1/normal] Par de elementos com diferença menor que o limiar em posições não adjacentes, deve retornar True
    assert has_close_elements([1.0, 5.0, 10.0, 1.05], 0.1) == True


def test_c4_r1():
    # [R1/normal] Todos os pares distam mais que o limiar, deve retornar False
    assert has_close_elements([1.0, 10.0, 20.0, 30.0], 5.0) == False


def test_c5_r1():
    # [R1/fronteira] Diferença exatamente igual ao limiar: a especificação pede distância 'menor que' o limiar, logo não deve ser considerada próxima; retorna False
    assert has_close_elements([1.0, 2.0], 1.0) == False


def test_c6_r1():
    # [R1/fronteira] Diferença ligeiramente menor que o limiar, deve retornar True
    assert has_close_elements([1.0, 2.0], 1.0001) == True


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento não possui par de números, deve retornar False
    assert has_close_elements([1.0], 0.5) == False


def test_c8_r1():
    # [R1/fronteira] Lista vazia não possui par de números, deve retornar False
    assert has_close_elements([], 0.5) == False


def test_c9_r1():
    # [R1/fronteira] Números duplicados têm distância zero, que é menor que qualquer limiar positivo; deve retornar True
    assert has_close_elements([3.0, 3.0], 0.1) == True


def test_c10_r1():
    # [R1/fronteira] Números negativos próximos entre si; deve retornar True
    assert has_close_elements([-5.0, -4.9, 2.0], 0.2) == True


def test_c11_r1():
    # [R1/fronteira] Limiar zero: nenhuma diferença é estritamente menor que zero, deve retornar False mesmo com números repetidos? Distância 0 não é menor que 0, portanto False
    assert has_close_elements([1.0, 1.0], 0.0) == False
