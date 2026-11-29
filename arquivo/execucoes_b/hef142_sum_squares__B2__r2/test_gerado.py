"""Testes gerados pela condição B2 (agente v2) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: [1,2,3] -> índice 0 é múltiplo de 3 (1^2=1), índices 1 e 2 não são alterados; soma 1+2+3=6
    assert sum_squares([1, 2, 3]) == 6


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista vazia retorna 0
    assert sum_squares([]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativos: [-1,-5,2,-1,-5] -> índice 0 quadrado (1), índice 3 quadrado (1), índice 4 cubo (-125), índices 1 e 2 inalterados; soma -126
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_c4_r1():
    # [R1/normal] Índice 0 é múltiplo de 3 e de 4: deve ser elevado ao quadrado, não ao cubo
    assert sum_squares([3]) == 9


def test_c5_r1():
    # [R1/normal] Elemento negativo em índice 0: o quadrado é positivo
    assert sum_squares([-4]) == 16


def test_c6_r1():
    # [R1/normal] Índice 1 (não múltiplo de 3 nem de 4) permanece inalterado
    assert sum_squares([0, 7]) == 7


def test_c7_r1():
    # [R1/normal] Índice 2 (não múltiplo de 3 nem de 4) permanece inalterado
    assert sum_squares([0, 0, 5]) == 5


def test_c8_r1():
    # [R1/normal] Índice 3 é múltiplo de 3 e não de 4: elevado ao quadrado
    assert sum_squares([0, 0, 0, 2]) == 4


def test_c9_r1():
    # [R1/normal] Índice 4 é múltiplo de 4 e não de 3: elevado ao cubo
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_c10_r1():
    # [R1/normal] Índice 6 é múltiplo de 3 e não de 4: elevado ao quadrado
    assert sum_squares([0, 0, 0, 0, 0, 0, 3]) == 9


def test_c11_r1():
    # [R1/normal] Índice 8 é múltiplo de 4 e não de 3: elevado ao cubo
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 2]) == 8


def test_c12_r1():
    # [R1/normal] Índice 12 é múltiplo de 3 e de 4: prevalece o quadrado
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]) == 4


def test_c13_r1():
    # [R1/fronteira] Todos os valores zero resultam em soma zero
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 0


def test_c14_r1():
    # [R1/fronteira] Lista de tamanho 1 com valor 1 em índice 0
    assert sum_squares([1]) == 1


def test_c15_r1():
    # [R1/fronteira] Lista de tamanho 3: apenas índice 0 é elevado ao quadrado; índices 1 e 2 permanecem. [2,3,4] -> 4+3+4=11
    assert sum_squares([2, 3, 4]) == 11


def test_c16_r1():
    # [R1/fronteira] Lista de tamanho 4: índices 0 e 3 são quadrados, índices 1 e 2 permanecem. [2,2,2,2] -> 4+2+2+4=12
    assert sum_squares([2, 2, 2, 2]) == 12


def test_c17_r1():
    # [R1/fronteira] Lista de tamanho 5: índice 4 é cubo; demais índices seguem a regra. [1,1,1,1,2] -> 1+1+1+1+8=12
    assert sum_squares([1, 1, 1, 1, 2]) == 12


def test_c18_r1():
    # [R1/normal] Lista de 10 elementos positivos com quadrados (índices 0,3,6,9) e cubos (índices 4,8). [1..10] -> 1+2+3+64+5+36+7+512+81+10=721
    assert sum_squares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 721


def test_c19_r1():
    # [R1/normal] Lista de 7 negativos iguais a -2: quadrados nos índices 0,3,6 e cubo no índice 4. Soma: 4-2-2+4-8-2+4=-2
    assert sum_squares([-2, -2, -2, -2, -2, -2, -2]) == -2


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) deve gerar erro ao iterar
    with pytest.raises(TypeError):
        sum_squares(5)


def test_c21_r1():
    # [R1/invalida] Lista contendo string em posição de elevação deve gerar erro
    with pytest.raises(TypeError):
        sum_squares(['a'])
