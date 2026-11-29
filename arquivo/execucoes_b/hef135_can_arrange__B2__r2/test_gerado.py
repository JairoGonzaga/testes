"""Testes gerados pela condição B2 (agente v2) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o maior índice cujo elemento não é maior que o anterior é 3 (4 > 3 em índice 3)
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: array estritamente crescente não tem violação, retorna -1
    assert can_arrange([1, 2, 3]) == -1


def test_c3_r1():
    # [R1/normal] Violação única no fim do array (último elemento menor que o anterior)
    assert can_arrange([1, 2, 3, 0]) == 3


def test_c4_r1():
    # [R1/normal] Violação única no início: índice 1 é menor que índice 0, mas não há outras violações
    assert can_arrange([5, 1, 6, 7]) == 1


def test_c5_r1():
    # [R1/normal] Há várias violações; deve retornar o MAIOR índice entre elas
    assert can_arrange([5, 1, 3, 2, 4]) == 3


def test_c6_r1():
    # [R1/normal] Várias violações espalhadas; o maior índice é o último índice com violação
    assert can_arrange([4, 3, 2, 1]) == 3


def test_c7_r1():
    # [R1/normal] Violação no penúltimo índice, último elemento maior que o anterior
    assert can_arrange([1, 3, 2, 4]) == 2


def test_c8_r1():
    # [R1/normal] Array com valores negativos, sem violação (crescente), retorna -1
    assert can_arrange([-5, -3, -1, 0, 2]) == -1


def test_c9_r1():
    # [R1/normal] Array com valores negativos e uma violação, retorna o índice correspondente
    assert can_arrange([-1, -3, 0]) == 1


def test_c10_r1():
    # [R1/normal] Array decrescente: todo índice a partir de 1 é violação; o maior é o último
    assert can_arrange([9, 8, 7, 6, 5]) == 4


def test_c11_r1():
    # [R1/normal] Violação no último índice de array com muitos elementos crescentes antes
    assert can_arrange([1, 2, 3, 4, 5, 6, 7, 8, 9, 2]) == 9


def test_c12_r1():
    # [R1/normal] Violação com valores de ponto flutuante
    assert can_arrange([1.5, 2.5, 2.0, 3.0]) == 2


def test_c13_r1():
    # [R1/normal] Valores de ponto flutuante estritamente crescentes, retorna -1
    assert can_arrange([0.1, 0.2, 0.3]) == -1


def test_c14_r1():
    # [R1/normal] Violação logo no segundo elemento de array de dois elementos decrescentes
    assert can_arrange([2, 1]) == 1


def test_c15_r1():
    # [R1/normal] Array de dois elementos crescentes, sem violação
    assert can_arrange([1, 2]) == -1


def test_c16_r1():
    # [R1/fronteira] Limite: array de um único elemento não tem elemento anterior, retorna -1
    assert can_arrange([7]) == -1


def test_c17_r1():
    # [R1/fronteira] Limite: array vazio não tem elementos a verificar, retorna -1
    assert can_arrange([]) == -1


def test_c18_r1():
    # [R1/fronteira] Limite inferior do critério: elemento estritamente menor que o anterior é violação (índice 1)
    assert can_arrange([10, 9]) == 1


def test_c19_r1():
    # [R1/fronteira] Limite superior do critério: elemento estritamente maior que o anterior não é violação, retorna -1
    assert can_arrange([10, 11]) == -1


def test_c20_r1():
    # [R1/fronteira] Valores muito próximos mas em ordem crescente, sem violação
    assert can_arrange([1.0, 1.0000001, 1.0000002]) == -1


def test_c21_r1():
    # [R1/fronteira] Violação entre elementos muito próximos, decrescentes no último par
    assert can_arrange([1.0, 1.0000002, 1.0000001]) == 2


def test_c22_r1():
    # [R1/fronteira] Inteiros muito grandes, sem violação
    assert can_arrange([10**30, 10**30 + 1]) == -1


def test_c23_r1():
    # [R1/invalida] Entrada que não é sequência (None) não é suportada; a função deve falhar
    with pytest.raises(TypeError):
        can_arrange(None)
