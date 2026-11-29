"""Testes gerados pela condição B (agente) para hef000_has_close_elements."""

import math

import pytest

from alvo import has_close_elements


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: nenhum par de números está mais próximo que o limiar; deve retornar False
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) == False


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: existe um par (2.8 e 3.0) mais próximo que o limiar; deve retornar True
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) == True


def test_c3_r1():
    # [R1/normal] Lista com dois números iguais: a distância é zero, menor que qualquer limiar positivo; deve retornar True
    assert has_close_elements([1.0, 1.0], 0.1) == True


def test_c4_r1():
    # [R1/normal] Lista com um único elemento não possui par de números; deve retornar False
    assert has_close_elements([5.0], 1.0) == False


def test_c5_r1():
    # [R1/fronteira] Lista vazia não possui pares; deve retornar False
    assert has_close_elements([], 1.0) == False


def test_c6_r1():
    # [R1/fronteira] Distância exatamente igual ao limiar não é 'mais próxima que' o limiar; deve retornar False
    assert has_close_elements([1.0, 2.0], 1.0) == False


def test_c7_r1():
    # [R1/fronteira] Distância ligeiramente menor que o limiar; deve retornar True
    assert has_close_elements([1.0, 2.0], 1.0000001) == True


def test_c8_r1():
    # [R1/fronteira] Limiar zero: nenhuma distância é estritamente menor que zero, mesmo com valores iguais; deve retornar False
    assert has_close_elements([1.0, 1.0], 0.0) == False


def test_c9_r1():
    # [R1/normal] Números negativos: o par mais próximo (-3.0 e -2.9) está abaixo do limiar; deve retornar True
    assert has_close_elements([-5.0, -3.0, -2.9, 0.0], 0.2) == True


def test_c10_r1():
    # [R1/normal] Pares próximos apenas em ordem não adjacente na lista; a verificação deve considerar todos os pares e retornar True
    assert has_close_elements([1.0, 10.0, 2.0, 20.0], 1.5) == True


def test_c11_r1():
    # [R1/normal] Todos os pares estão distantes mais que o limiar, incluindo elementos em ordem decrescente; deve retornar False
    assert has_close_elements([9.0, 5.0, 1.0], 3.0) == False
