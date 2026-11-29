"""Testes gerados pela condição B2 (agente v2) para hef142_sum_squares."""

import math

import pytest

from alvo import sum_squares


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: [1,2,3] -> índice 0 é múltiplo de 3 (1^2=1), índice 1 e 2 não alterados (2+3); soma = 1+2+3 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista vazia retorna 0
    assert sum_squares([]) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com negativos: [-1,-5,2,-1,-5] -> índice 0: (-1)^2=1; índice 3 (múltiplo de 3, não de 4... 3%4!=0 e 3%3==0): (-1)^2=1; índice 4 (múltiplo de 4, não de 3): (-5)^3=-125; índice 1 e
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


def test_c4_r1():
    # [R1/normal] Lista de um único elemento: índice 0 é múltiplo de 3, logo elevado ao quadrado
    assert sum_squares([5]) == 25


def test_c5_r1():
    # [R1/normal] Lista de um único elemento negativo: quadrado é positivo
    assert sum_squares([-4]) == 16


def test_c6_r1():
    # [R1/normal] Apenas índice 0 é múltiplo de 3 e 4 simultaneamente; deve ser elevado ao quadrado (regra de 3 tem precedência), não ao cubo
    assert sum_squares([2]) == 4


def test_c7_r1():
    # [R1/normal] Índice 1 (não múltiplo de 3 nem 4) não é alterado; elemento único em posição 1 com lista de dois elementos [0,7]: índice 0 -> 0^2=0, índice 1 inalterado -> soma 7
    assert sum_squares([0, 7]) == 7


def test_c8_r1():
    # [R1/normal] Índice 2 (não múltiplo de 3 nem 4) não é alterado; [0,0,3] -> soma 3
    assert sum_squares([0, 0, 3]) == 3


def test_c9_r1():
    # [R1/normal] Índice 3 é múltiplo de 3 (e não de 4): deve ser elevado ao quadrado; [0,0,0,2] -> 2^2=4
    assert sum_squares([0, 0, 0, 2]) == 4


def test_c10_r1():
    # [R1/normal] Índice 4 é múltiplo de 4 e não de 3: deve ser elevado ao cubo; [0,0,0,0,2] -> 2^3=8
    assert sum_squares([0, 0, 0, 0, 2]) == 8


def test_c11_r1():
    # [R1/normal] Índice 8 é múltiplo de 4 e não de 3: cubo; [0]*8 + [3] -> 27
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 3]) == 27


def test_c12_r1():
    # [R1/normal] Índice 6 é múltiplo de 3 (e não de 4): quadrado; [0]*6 + [3] -> 9
    assert sum_squares([0, 0, 0, 0, 0, 0, 3]) == 9


def test_c13_r1():
    # [R1/normal] Índice 12 é múltiplo de 3 e de 4: deve ser elevado ao quadrado (prevalece regra de 3); [0]*12 + [3] -> 9
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3]) == 9


def test_c14_r1():
    # [R1/normal] Índice 5 não é múltiplo de 3 nem 4: inalterado; [0]*5 + [7] -> 7
    assert sum_squares([0, 0, 0, 0, 0, 7]) == 7


def test_c15_r1():
    # [R1/normal] Combinação: [1,2,3,4,5,6,7,8] -> índices 0,3,6 elevados ao quadrado (1,16,49), índice 4 ao cubo (125), demais inalterados (2,3,5? não: índices 1,2,5,7 -> 2,3,6,8); soma = 1+2+3+16+125+6+49+8 = 210
    assert sum_squares([1, 2, 3, 4, 5, 6, 7, 8]) == 210


def test_c16_r1():
    # [R1/normal] Zeros em todas as posições produzem soma zero independentemente das potências
    assert sum_squares([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 0


def test_c17_r1():
    # [R1/normal] Negativo no índice múltiplo de 4 (não de 3): cubo preserva sinal; [0,0,0,0,-2] -> -8
    assert sum_squares([0, 0, 0, 0, -2]) == -8


def test_c18_r1():
    # [R1/normal] Negativo no índice múltiplo de 3: quadrado é positivo; [-3,0,0] -> 9
    assert sum_squares([-3, 0, 0]) == 9


def test_c19_r1():
    # [R1/normal] Lista de dois elementos: índice 0 ao quadrado, índice 1 inalterado; [3,4] -> 9+4 = 13
    assert sum_squares([3, 4]) == 13


def test_c20_r1():
    # [R1/fronteira] Fronteira entre índice 3 (quadrado) e índice 4 (cubo): [0,0,0,1,1] -> 1 + 1 = 2
    assert sum_squares([0, 0, 0, 1, 1]) == 2


def test_c21_r1():
    # [R1/fronteira] Fronteira em torno do índice 4 com valor 2: cubo=8 e índice 5 inalterado; [0,0,0,0,2,2] -> 8+2 = 10
    assert sum_squares([0, 0, 0, 0, 2, 2]) == 10


def test_c22_r1():
    # [R1/normal] Valores grandes: quadrado de 10^6 no índice 0 e cubo de 10^3 no índice 4
    assert sum_squares([1000000, 0, 0, 0, 1000]) == 10**12 + 10**9


def test_c23_r1():
    # [R1/invalida] Entrada que não é lista: a função espera uma lista de inteiros; passar None deve falhar ao iterar
    with pytest.raises(TypeError):
        sum_squares(None)
