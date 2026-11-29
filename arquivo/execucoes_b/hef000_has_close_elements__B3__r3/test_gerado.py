"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef000_has_close_elements."""

import math

import pytest

from alvo import has_close_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring sem pares próximos (resultado esperado False)
    r = has_close_elements([1.0, 2.0, 3.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com par próximo (resultado esperado True)
    r = has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Lista vazia, sem pares
    r = has_close_elements([], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Lista com um único elemento, sem pares
    r = has_close_elements([1.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Dois elementos próximos, diferença menor que o limiar
    r = has_close_elements([1.0, 1.1], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Dois elementos distantes, diferença maior que o limiar
    r = has_close_elements([1.0, 3.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Elementos iguais (diferença zero) com limiar positivo
    r = has_close_elements([2.0, 2.0], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Par próximo na ordem decrescente
    r = has_close_elements([5.0, 1.0, 1.05], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Par próximo não adjacente na lista
    r = has_close_elements([1.0, 5.0, 1.05, 9.0], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Números negativos próximos
    r = has_close_elements([-3.0, -1.0, -2.9], 0.2)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Números negativos e positivos sem pares próximos
    r = has_close_elements([-2.0, 0.0, 2.0], 1.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Valores decimais pequenos com par próximo
    r = has_close_elements([0.001, 0.0015, 0.5], 0.001)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Diferença exatamente igual ao limiar (limite inferior da comparação estrita)
    r = has_close_elements([1.0, 1.5], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Diferença um pouco menor que o limiar
    r = has_close_elements([1.0, 1.4], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Diferença um pouco maior que o limiar
    r = has_close_elements([1.0, 1.6], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Limiar zero com elementos distintos (nenhum par é mais próximo que zero)
    r = has_close_elements([1.0, 2.0], 0.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Limiar zero com elementos iguais (diferença zero não é menor que zero)
    r = has_close_elements([1.0, 1.0], 0.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Lista com três elementos onde só o último par é próximo
    r = has_close_elements([1.0, 4.0, 4.05], 0.1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] Limiar muito grande, todos os pares são mais próximos que o limiar
    r = has_close_elements([1.0, 10.0, 100.0], 1000.0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Lista com muitos elementos sem nenhum par próximo
    r = has_close_elements([0.0, 10.0, 20.0, 30.0, 40.0], 5.0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Lista com repetição de um valor que cria par próximo
    r = has_close_elements([1.0, 2.0, 3.0, 2.0], 0.5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/invalida] Limiar negativo (fora do domínio esperado, sem regra que defina o resultado; caso de robustez)
    r = has_close_elements([1.0, 1.0], -0.5)
    assert type(r).__name__ == 'bool'
    assert r == False
