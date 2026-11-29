"""Testes gerados pela condição B2 (agente v2) para hef000_has_close_elements."""

import math

import pytest

from alvo import has_close_elements


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: nenhum par de números está mais próximo que o limiar
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) == False


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: existe par (2.8, 3.0) com distância 0.2 < 0.3
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) == True


def test_c3_r1():
    # [R1/normal] Lista vazia não possui pares, portanto nenhum par está próximo
    assert has_close_elements([], 0.5) == False


def test_c4_r1():
    # [R1/normal] Lista com um único elemento não possui pares
    assert has_close_elements([1.0], 0.5) == False


def test_c5_r1():
    # [R1/normal] Dois números idênticos têm distância 0, logo estão mais próximos que qualquer limiar positivo
    assert has_close_elements([2.0, 2.0], 0.1) == True


def test_c6_r1():
    # [R1/normal] Par próximo localizado no início da lista
    assert has_close_elements([1.0, 1.05, 10.0, 20.0], 0.1) == True


def test_c7_r1():
    # [R1/normal] Par próximo localizado no final da lista
    assert has_close_elements([1.0, 10.0, 20.0, 30.0, 30.05], 0.1) == True


def test_c8_r1():
    # [R1/normal] Números em ordem decrescente com par próximo
    assert has_close_elements([9.0, 5.0, 5.1, 1.0], 0.2) == True


def test_c9_r1():
    # [R1/normal] Números em ordem decrescente sem par próximo
    assert has_close_elements([9.0, 5.0, 2.0, 1.0], 0.5) == False


def test_c10_r1():
    # [R1/normal] Números negativos com par próximo
    assert has_close_elements([-5.0, -4.95, 3.0], 0.1) == True


def test_c11_r1():
    # [R1/normal] Números negativos sem par próximo
    assert has_close_elements([-10.0, -5.0, -1.0], 1.0) == False


def test_c12_r1():
    # [R1/normal] Par próximo cruzando zero (-0.05 e 0.05) com distância 0.1 menor que limiar 0.2
    assert has_close_elements([-0.05, 0.05, 3.0], 0.2) == True


def test_c13_r1():
    # [R1/normal] Lista com vários pares e todos distantes entre si acima do limiar
    assert has_close_elements([0.0, 2.0, 4.0, 6.0, 8.0], 1.5) == False


def test_c14_r1():
    # [R1/fronteira] Distância exatamente igual ao limiar (0.5): 'mais próximos que' é estrito, logo deve ser False
    assert has_close_elements([1.0, 1.5], 0.5) == False


def test_c15_r1():
    # [R1/fronteira] Distância logo abaixo do limiar (0.4 < 0.5): deve ser True
    assert has_close_elements([1.0, 1.4], 0.5) == True


def test_c16_r1():
    # [R1/fronteira] Distância logo acima do limiar (0.6 > 0.5): deve ser False
    assert has_close_elements([1.0, 1.6], 0.5) == False


def test_c17_r1():
    # [R1/fronteira] Limiar zero: nenhuma distância é estritamente menor que 0, mesmo para números idênticos
    assert has_close_elements([2.0, 2.0], 0.0) == False


def test_c18_r1():
    # [R1/fronteira] Limiar negativo: nenhuma distância (não negativa) é menor que um limiar negativo
    assert has_close_elements([2.0, 2.0], -1.0) == False


def test_c19_r1():
    # [R1/fronteira] Limiar zero com lista de elementos distintos: False
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) == False


def test_c20_r1():
    # [R1/normal] Números com parte fracionária: par (1.25, 1.3) com distância 0.05 < 0.1
    assert has_close_elements([1.25, 1.3, 7.7], 0.1) == True


def test_c21_r1():
    # [R1/normal] Números fracionários sem par próximo abaixo do limiar
    assert has_close_elements([0.1, 0.5, 0.9], 0.3) == False


def test_c22_r1():
    # [R1/invalida] Limiar não numérico deve gerar TypeError ao comparar distância
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], '0.5')


def test_c23_r1():
    # [R1/invalida] Lista contendo valor não numérico deve gerar TypeError na subtração
    with pytest.raises(TypeError):
        has_close_elements([1.0, 'a'], 0.5)


def test_c24_r1():
    # [R1/invalida] Argumento numbers não iterável (inteiro) deve gerar TypeError
    with pytest.raises(TypeError):
        has_close_elements(5, 0.5)
