"""Testes gerados pela condição B2 (agente v2) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: [1,2,3] -> índice 0 (múltiplo de 3) eleva ao quadrado 1; demais índices não alterados; soma 1+2+9=12... ver nota: índice 0 é múltiplo de 3 e de 4, a regra de cubo exige não ser m
    assert sum_squares([1, 2, 3]) == 6


def test_c2_r1():
    # [R1/normal] Lista vazia retorna soma 0
    assert sum_squares([]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativos: [-1,-5,2,-1,-5] -> índice 0 quadrado (1), índice 3 cubo (-1 -> -1), demais inalterados: 1-5+2-1-5 = -8 ... índice 0 e 3: índice 3 é múltiplo de 3 (quadrado), logo (
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_c4_r1():
    # [R1/normal] Único elemento no índice 0 (múltiplo de 3) é elevado ao quadrado
    assert sum_squares([3]) == 9


def test_c5_r1():
    # [R1/normal] Elemento no índice 1 não é múltiplo de 3 nem de 4 e permanece inalterado
    assert sum_squares([0, 7]) == 7


def test_c6_r1():
    # [R1/normal] Elemento no índice 2 (não múltiplo de 3 nem de 4) permanece inalterado
    assert sum_squares([0, 0, 5]) == 5


def test_c7_r1():
    # [R1/fronteira] Índice 3 é múltiplo de 3 e não de 4: deve ser elevado ao quadrado (2^2=4)
    assert sum_squares([0, 0, 0, 2]) == 4


def test_c8_r1():
    # [R1/fronteira] Índice 4 é múltiplo de 4 e não de 3: deve ser elevado ao cubo (2^3=8)
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_c9_r1():
    # [R1/fronteira] Índice 5 não é múltiplo de 3 nem de 4 (fronteira logo após 4): inalterado
    assert sum_squares([0, 0, 0, 0, 0, 2]) == 2


def test_c10_r1():
    # [R1/fronteira] Índice 8 não é múltiplo de 3 nem de 4 (8 é múltiplo de 4!) -> cubo: 8 é múltiplo de 4, logo cubo de 2 = 8
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 2]) == 8


def test_c11_r1():
    # [R1/fronteira] Índice 12 é múltiplo de 3 e de 4: deve ser elevado ao quadrado, não ao cubo (2^2=4)
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]) == 4


def test_c12_r1():
    # [R1/normal] Índice 6 é múltiplo de 3 e não de 4: quadrado (3^2=9)
    assert sum_squares([0, 0, 0, 0, 0, 0, 3]) == 9


def test_c13_r1():
    # [R1/normal] Índice 16 é múltiplo de 4 e não de 3: cubo (2^3=8)
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]) == 8


def test_c14_r1():
    # [R1/normal] Valor zero elevado ao quadrado ou cubo permanece zero
    assert sum_squares([0, 0, 0, 0]) == 0


def test_c15_r1():
    # [R1/normal] Cubo de número negativo no índice 4 (-2^3 = -8)
    assert sum_squares([0, 0, 0, 0, -2]) == -8


def test_c16_r1():
    # [R1/normal] Quadrado de número negativo no índice 3 é positivo (-2^2 = 4)
    assert sum_squares([0, 0, 0, -2]) == 4


def test_c17_r1():
    # [R1/normal] Lista com um único elemento no índice 0 de valor negativo: quadrado positivo
    assert sum_squares([-4]) == 16


def test_c18_r1():
    # [R1/normal] Mistura de índices de todas as regras em lista de 5 elementos todos iguais a 1: índices 0,3 (quadrado) e 4 (cubo) -> 1+1+1+1+1=5, índice 1 e 2 inalterados
    assert sum_squares([1, 1, 1, 1, 1]) == 5


def test_c19_r1():
    # [R1/normal] Lista de 13 zeros com 1 no índice 12 (múltiplo de 3 e 4 -> quadrado): resultado 1
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]) == 1


def test_c20_r1():
    # [R1/normal] Valores grandes no índice 0 e 4: 10^3 ao quadrado e 2^3 ao cubo somados
    assert sum_squares([10, 0, 0, 0, 2]) == 108


def test_c21_r1():
    # [R1/normal] Lista longa com índices múltiplos de 3 e 4 com valor 2 em todas as posições: soma calculada pelas regras
    assert sum_squares([2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == 42


def test_c22_r1():
    # [R1/invalida] Entrada não é lista (None): comportamento de erro esperado ao iterar
    with pytest.raises(TypeError):
        sum_squares(None)
