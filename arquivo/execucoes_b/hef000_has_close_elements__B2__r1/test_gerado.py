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
    # [R1/normal] Lista vazia não tem pares, portanto retorna False
    assert has_close_elements([], 0.5) == False


def test_c4_r1():
    # [R1/normal] Lista com um único elemento não tem pares, portanto retorna False
    assert has_close_elements([1.0], 0.5) == False


def test_c5_r1():
    # [R1/normal] Dois números idênticos têm distância 0, menor que qualquer limiar positivo
    assert has_close_elements([2.0, 2.0], 0.1) == True


def test_c6_r1():
    # [R1/normal] Par mais próximo no fim da lista, com elementos de ordem não crescente
    assert has_close_elements([5.0, 1.0, 9.0, 1.05], 0.1) == True


def test_c7_r1():
    # [R1/normal] Números negativos: par (-3.0, -2.9) com distância 0.1 < 0.5
    assert has_close_elements([-5.0, -3.0, -2.9, 0.0], 0.5) == True


def test_c8_r1():
    # [R1/normal] Números negativos sem pares suficientemente próximos
    assert has_close_elements([-10.0, -5.0, -1.0], 1.0) == False


def test_c9_r1():
    # [R1/normal] Lista com números de sinais mistos e par próximo cruzando zero
    assert has_close_elements([-0.1, 0.1, 10.0], 0.5) == True


def test_c10_r1():
    # [R1/normal] Números decimais com par próximo (1.5 e 1.7) dentro do limiar 0.25
    assert has_close_elements([1.5, 3.9, 1.7], 0.25) == True


def test_c11_r1():
    # [R1/normal] Números decimais sem nenhum par dentro do limiar 0.25
    assert has_close_elements([1.5, 3.9, 6.2], 0.25) == False


def test_c12_r1():
    # [R1/normal] Números grandes próximos entre si (distância 1 em 1e6) com limiar 2
    assert has_close_elements([1000000.0, 1000001.0, 5.0], 2.0) == True


def test_c13_r1():
    # [R1/normal] Vários números todos afastados, sem pares dentro do limiar
    assert has_close_elements([1.0, 10.0, 20.0, 30.0, 40.0], 5.0) == False


def test_c14_r1():
    # [R1/normal] Par próximo presente apenas no início da lista
    assert has_close_elements([0.0, 0.05, 7.0, 13.0], 0.1) == True


def test_c15_r1():
    # [R1/fronteira] Distância exatamente igual ao limiar (2.0 e 2.5, distância 0.5) não é 'mais próxima que' o limiar: retorna False
    assert has_close_elements([2.0, 2.5], 0.5) == False


def test_c16_r1():
    # [R1/fronteira] Distância imediatamente menor que o limiar (2.0 e 2.49, distância 0.49 < 0.5) retorna True
    assert has_close_elements([2.0, 2.49], 0.5) == True


def test_c17_r1():
    # [R1/fronteira] Distância imediatamente maior que o limiar (2.0 e 2.51, distância 0.51 > 0.5) retorna False
    assert has_close_elements([2.0, 2.51], 0.5) == False


def test_c18_r1():
    # [R1/fronteira] Limiar zero: nenhum par pode ter distância estritamente menor que 0 (números distintos)
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) == False


def test_c19_r1():
    # [R1/fronteira] Limiar zero com números idênticos: distância 0 não é menor que 0, retorna False
    assert has_close_elements([4.0, 4.0], 0.0) == False


def test_c20_r1():
    # [R1/fronteira] Lista com um único elemento e limiar grande continua sem pares, retorna False
    assert has_close_elements([3.0], 100.0) == False


def test_c21_r1():
    # [R1/fronteira] Lista vazia com limiar grande, sem pares, retorna False
    assert has_close_elements([], 1000.0) == False


def test_c22_r1():
    # [R1/fronteira] Números reais com valor exato na fronteira usando 0.1 e 0.2 com limiar 0.1 (distância exatamente 0.1 não é menor): retorna False
    assert has_close_elements([0.1, 0.2, 5.0], 0.1) == False


def test_c23_r1():
    # [R1/invalida] Lista com elemento não numérico (string) deve gerar TypeError ao calcular diferenças
    with pytest.raises(TypeError):
        has_close_elements([1.0, 'a', 3.0], 0.5)


def test_c24_r1():
    # [R1/invalida] Limiar não numérico (string) deve gerar TypeError ao comparar com a distância
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], '0.5')
