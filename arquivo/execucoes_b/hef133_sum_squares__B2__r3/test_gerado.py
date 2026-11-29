"""Testes gerados pela condição B2 (agente v2) para hef133_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos simples: exemplo da docstring [1,2,3] -> 14
    assert sum_squares([1, 2, 3]) == 14


def test_c2_r1():
    # [R1/normal] Exemplo da docstring [1,4,9] -> 98
    assert sum_squares([1, 4, 9]) == 98


def test_c3_r1():
    # [R1/normal] Exemplo da docstring [1,3,5,7] -> 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com decimais positivos e zero [1.4,4.2,0] -> 29 (ceil: 2,5,0)
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_c5_r1():
    # [R1/normal] Exemplo da docstring com negativo fracionário [-2.4,1,1] -> 6 (ceil(-2.4)=-2, quadrado 4)
    assert sum_squares([-2.4, 1, 1]) == 6


def test_c6_r1():
    # [R1/normal] Lista vazia: soma de nenhum elemento é 0
    assert sum_squares([]) == 0


def test_c7_r1():
    # [R1/normal] Um único elemento inteiro positivo
    assert sum_squares([5]) == 25


def test_c8_r1():
    # [R1/normal] Um único elemento inteiro negativo
    assert sum_squares([-3]) == 9


def test_c9_r1():
    # [R1/normal] Apenas zeros
    assert sum_squares([0, 0, 0]) == 0


def test_c10_r1():
    # [R1/normal] Elementos negativos inteiros, soma de quadrados
    assert sum_squares([-1, -2, -3]) == 14


def test_c11_r1():
    # [R1/fronteira] Valor fracionário pequeno positivo arredonda para cima: 0.1 -> ceil 1 -> quadrado 1
    assert sum_squares([0.1]) == 1


def test_c12_r1():
    # [R1/fronteira] Valor fracionário pequeno negativo arredonda para cima (em direção a zero): -0.1 -> ceil 0 -> quadrado 0
    assert sum_squares([-0.1]) == 0


def test_c13_r1():
    # [R1/fronteira] Inteiro exato não é alterado pelo arredondamento: 2.0 -> 2 -> 4
    assert sum_squares([2.0]) == 4


def test_c14_r1():
    # [R1/fronteira] Negativo inteiro exato: -2.0 -> -2 -> 4
    assert sum_squares([-2.0]) == 4


def test_c15_r1():
    # [R1/fronteira] Limite entre 1.0 e 1.000001: ceil(1.000001)=2 -> 4
    assert sum_squares([1.000001]) == 4


def test_c16_r1():
    # [R1/fronteira] Negativo logo abaixo de -1: -1.5 -> ceil -1 -> quadrado 1
    assert sum_squares([-1.5]) == 1


def test_c17_r1():
    # [R1/normal] Mistura de inteiros, decimais e negativos
    assert sum_squares([2.5, -1.2, 3.9]) == 14


def test_c18_r1():
    # [R1/normal] Lista com repetições
    assert sum_squares([2, 2, 2, 2]) == 16


def test_c19_r1():
    # [R1/normal] Lista longa de inteiros 1..10
    assert sum_squares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 385


def test_c20_r1():
    # [R1/normal] Decimais positivos que arredondam para cima: 1.2, 2.2, 3.2 -> 2,3,4 -> 4+9+16=29
    assert sum_squares([1.2, 2.2, 3.2]) == 29


def test_c21_r1():
    # [R1/normal] Valores grandes inteiros
    assert sum_squares([100, 200]) == 50000


def test_c22_r1():
    # [R1/invalida] Entrada não é lista: a especificação não define o comportamento para escalar; verifica-se que a função rejeita um valor não iterável
    with pytest.raises(TypeError):
        sum_squares(5)
