"""Testes gerados pela condição B (agente) para hef000_has_close_elements."""

import math

import pytest

from alvo import has_close_elements


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: nenhum par de números está mais próximo que o limiar 0.5 (1.0, 2.0 e 3.0 distam 1.0 entre si)
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) == False


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: os valores 2.8 e 3.0 distam 0.2, menos que o limiar 0.3
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) == True


def test_c3_r1():
    # [R1/normal] Lista com apenas dois elementos cuja distância é menor que o limiar
    assert has_close_elements([1.0, 1.1], 0.5) == True


def test_c4_r1():
    # [R1/normal] Lista com apenas dois elementos cuja distância é maior que o limiar
    assert has_close_elements([1.0, 3.0], 0.5) == False


def test_c5_r1():
    # [R1/normal] Os elementos próximos estão em posições não adjacentes da lista; a verificação deve considerar todos os pares
    assert has_close_elements([1.0, 5.0, 9.0, 1.05], 0.1) == True


def test_c6_r1():
    # [R1/normal] Números negativos próximos entre si são detectados
    assert has_close_elements([-3.0, -1.0, 2.0], 0.5) == False


def test_c7_r1():
    # [R1/normal] Números negativos com distância menor que o limiar são detectados
    assert has_close_elements([-3.0, -2.9, 2.0], 0.5) == True


def test_c8_r1():
    # [R1/normal] Lista com valores repetidos: a distância entre iguais é zero, menor que qualquer limiar positivo
    assert has_close_elements([2.0, 2.0], 0.1) == True


def test_c9_r1():
    # [R1/fronteira] Distância exatamente igual ao limiar não é 'mais próxima que' o limiar: deve retornar False
    assert has_close_elements([1.0, 2.0], 1.0) == False


def test_c10_r1():
    # [R1/fronteira] Distância ligeiramente menor que o limiar deve retornar True
    assert has_close_elements([1.0, 2.0], 1.0000001) == True


def test_c11_r1():
    # [R1/fronteira] Distância ligeiramente maior que o limiar deve retornar False
    assert has_close_elements([1.0, 2.0], 0.9999999) == False


def test_c12_r1():
    # [R1/fronteira] Lista vazia não contém pares, portanto nenhum par está próximo
    assert has_close_elements([], 0.5) == False


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento não contém pares, portanto nenhum par está próximo
    assert has_close_elements([1.0], 0.5) == False


def test_c14_r1():
    # [R1/fronteira] Limiar zero: nenhuma distância é estritamente menor que zero, mesmo entre valores iguais, portanto deve retornar False
    assert has_close_elements([2.0, 2.0], 0.0) == False
