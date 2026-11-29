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
    # [R1/normal] Lista vazia: não há dois números, portanto nenhum par próximo
    assert has_close_elements([], 0.5) == False


def test_c4_r1():
    # [R1/normal] Lista com um único elemento: não há par, portanto False
    assert has_close_elements([1.0], 0.5) == False


def test_c5_r1():
    # [R1/normal] Dois números idênticos têm distância 0, que é menor que qualquer limiar positivo
    assert has_close_elements([2.0, 2.0], 0.1) == True


def test_c6_r1():
    # [R1/normal] Par próximo no fim da lista, não no início
    assert has_close_elements([1.0, 5.0, 9.0, 9.05], 0.1) == True


def test_c7_r1():
    # [R1/normal] Números em ordem decrescente com par próximo
    assert has_close_elements([10.0, 7.0, 4.0, 4.01, 1.0], 0.05) == True


def test_c8_r1():
    # [R1/normal] Números em ordem decrescente sem par dentro do limiar
    assert has_close_elements([10.0, 7.0, 4.0, 1.0], 2.0) == False


def test_c9_r1():
    # [R1/normal] Números negativos com par próximo
    assert has_close_elements([-5.0, -3.0, -2.9, 0.0], 0.2) == True


def test_c10_r1():
    # [R1/normal] Números negativos sem par próximo
    assert has_close_elements([-5.0, -3.0, -1.0], 0.5) == False


def test_c11_r1():
    # [R1/normal] Números decimais com par próximo em torno de zero
    assert has_close_elements([0.001, 0.5, 0.0015], 0.001) == False


def test_c12_r1():
    # [R1/normal] Números decimais com par próximo abaixo do limiar
    assert has_close_elements([0.001, 0.5, 0.0015], 0.001) == False


def test_c13_r1():
    # [R1/fronteira] Distância exatamente igual ao limiar: a regra exige distância MENOR que o limiar, logo False
    assert has_close_elements([1.0, 2.0], 1.0) == False


def test_c14_r1():
    # [R1/fronteira] Distância imediatamente menor que o limiar: deve ser True
    assert has_close_elements([1.0, 1.9], 1.0) == True


def test_c15_r1():
    # [R1/fronteira] Distância imediatamente maior que o limiar: deve ser False
    assert has_close_elements([1.0, 2.1], 1.0) == False


def test_c16_r1():
    # [R1/fronteira] Limiar zero: nenhuma distância é estritamente menor que 0 (distância 0 de números iguais também não é < 0)
    assert has_close_elements([1.0, 1.0], 0.0) == False


def test_c17_r1():
    # [R1/fronteira] Limiar zero com números distintos: nenhum par é mais próximo que 0
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) == False


def test_c18_r1():
    # [R1/fronteira] Limiar negativo: nenhuma distância (não negativa) é menor que um limiar negativo
    assert has_close_elements([1.0, 1.0], -1.0) == False


def test_c19_r1():
    # [R1/fronteira] Par próximo com o limiar bem acima da distância mínima entre pares distantes
    assert has_close_elements([1.0, 10.0, 20.0, 20.5], 1.0) == True


def test_c20_r1():
    # [R1/normal] Lista com muitos elementos sem nenhum par dentro do limiar
    assert has_close_elements([0.0, 2.0, 4.0, 6.0, 8.0, 10.0], 1.5) == False


def test_c21_r1():
    # [R1/normal] Números inteiros passados como int com par próximo
    assert has_close_elements([1, 5, 9, 10], 1.5) == True


def test_c22_r1():
    # [R1/invalida] Lista é None: entrada inválida, espera-se TypeError
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)


def test_c23_r1():
    # [R1/invalida] Limiar é None: entrada inválida, espera-se TypeError
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)
