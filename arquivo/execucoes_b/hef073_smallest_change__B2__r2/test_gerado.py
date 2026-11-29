"""Testes gerados pela condição B2 (agente v2) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: array não palindrômico com 4 trocas necessárias
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: uma única troca torna o array palindrômico
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: array já palindrômico retorna 0
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_c4_r1():
    # [R1/normal] Array de tamanho par já palindrômico retorna 0
    assert smallest_change([1, 2, 2, 1]) == 0


def test_c5_r1():
    # [R1/normal] Array de tamanho par com um único par de elementos diferentes precisa de 1 troca
    assert smallest_change([1, 2, 3, 4]) == 2


def test_c6_r1():
    # [R1/normal] Array de tamanho par com dois pares desiguais (1 2 2 3)
    assert smallest_change([1, 2, 2, 3]) == 1


def test_c7_r1():
    # [R1/normal] Array de tamanho par com dois pares desiguais espelhados (1 2 3 4 5 6) requer 3 trocas
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_c8_r1():
    # [R1/normal] Array com elementos iguais em todas as posições retorna 0
    assert smallest_change([7, 7, 7, 7, 7]) == 0


def test_c9_r1():
    # [R1/normal] Array com números negativos palindrômico retorna 0
    assert smallest_change([-1, 5, -1]) == 0


def test_c10_r1():
    # [R1/normal] Array com números negativos não palindrômico requer 1 troca
    assert smallest_change([-3, 0, 4, 9]) == 2


def test_c11_r1():
    # [R1/normal] Array com zeros e valores mistos, uma troca necessária
    assert smallest_change([0, 1, 0, 2]) == 1


def test_c12_r1():
    # [R1/normal] Array cujo espelhamento exige apenas uma troca no meio de elementos distintos (1 2 9 3 1)
    assert smallest_change([1, 2, 9, 3, 1]) == 1


def test_c13_r1():
    # [R1/normal] Array de tamanho 6 com uma diferença em um par
    assert smallest_change([5, 1, 2, 2, 1, 6]) == 1


def test_c14_r1():
    # [R1/normal] Array palindrômico longo com valores repetidos retorna 0
    assert smallest_change([3, 1, 4, 1, 5, 9, 5, 1, 4, 1, 3]) == 0


def test_c15_r1():
    # [R1/normal] Array com todos os elementos distintos de tamanho ímpar: cada par externo diferente conta uma troca
    assert smallest_change([1, 2, 3, 4, 5, 6, 7]) == 3


def test_c16_r1():
    # [R1/normal] Array em que a troca de um único elemento central não é necessária e o resultado é 0 por já ser palindrômico (lado a lado iguais)
    assert smallest_change([4, 8, 4]) == 0


def test_c17_r1():
    # [R1/normal] Array com dois pares desiguais e um par igual no centro
    assert smallest_change([1, 2, 5, 2, 9]) == 1


def test_c18_r1():
    # [R1/normal] Array com valores grandes e um par desigual
    assert smallest_change([1000, 2000, 3000, 1000]) == 1


def test_c19_r1():
    # [R1/fronteira] Array de um elemento é trivialmente palindrômico e retorna 0
    assert smallest_change([42]) == 0


def test_c20_r1():
    # [R1/fronteira] Array de dois elementos iguais é palindrômico e retorna 0
    assert smallest_change([5, 5]) == 0


def test_c21_r1():
    # [R1/fronteira] Array de dois elementos diferentes requer exatamente 1 troca
    assert smallest_change([5, 6]) == 1


def test_c22_r1():
    # [R1/fronteira] Array vazio é trivialmente palindrômico e retorna 0
    assert smallest_change([]) == 0


def test_c23_r1():
    # [R1/fronteira] Array de três elementos com extremos diferentes requer 1 troca
    assert smallest_change([1, 2, 3]) == 1
