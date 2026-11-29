"""Testes gerados pela condição B2 (agente v2) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] Lista estritamente crescente retorna True (exemplo da docstring)
    assert monotonic([1, 2, 4, 20]) == True


def test_c2_r1():
    # [R1/normal] Lista não monotônica (sobe, desce, sobe) retorna False (exemplo da docstring)
    assert monotonic([1, 20, 4, 10]) == False


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente retorna True (exemplo da docstring)
    assert monotonic([4, 1, 0, -10]) == True


def test_c4_r1():
    # [R1/normal] Lista crescente com um único elemento repetido (não estritamente crescente, mas não-decrescente) retorna True
    assert monotonic([1, 2, 2, 3]) == True


def test_c5_r1():
    # [R1/normal] Lista decrescente com elementos repetidos retorna True
    assert monotonic([5, 3, 3, 1]) == True


def test_c6_r1():
    # [R1/normal] Lista com todos os elementos iguais é monotônica e retorna True
    assert monotonic([7, 7, 7, 7]) == True


def test_c7_r1():
    # [R1/normal] Lista decrescente mas com um salto para cima no final retorna False
    assert monotonic([9, 5, 2, 6]) == False


def test_c8_r1():
    # [R1/normal] Lista crescente com um salto para baixo no final retorna False
    assert monotonic([1, 3, 5, 4]) == False


def test_c9_r1():
    # [R1/normal] Lista com oscilação inicial (desce depois sobe) retorna False
    assert monotonic([3, 1, 2]) == False


def test_c10_r1():
    # [R1/normal] Lista com números negativos crescente retorna True
    assert monotonic([-10, -5, -1, 0]) == True


def test_c11_r1():
    # [R1/normal] Lista com números negativos não monotônica retorna False
    assert monotonic([-3, -1, -2]) == False


def test_c12_r1():
    # [R1/normal] Lista de floats crescente retorna True
    assert monotonic([0.1, 0.5, 1.25, 3.0]) == True


def test_c13_r1():
    # [R1/normal] Lista de floats não monotônica retorna False
    assert monotonic([0.1, 0.5, 0.4]) == False


def test_c14_r1():
    # [R1/normal] Lista de strings em ordem lexicográfica crescente retorna True
    assert monotonic(['a', 'b', 'c']) == True


def test_c15_r1():
    # [R1/normal] Lista de strings em ordem não monotônica retorna False
    assert monotonic(['a', 'c', 'b']) == False


def test_c16_r1():
    # [R1/fronteira] Lista vazia é tratada como monotônica e retorna True
    assert monotonic([]) == True


def test_c17_r1():
    # [R1/fronteira] Lista com um único elemento é monotônica e retorna True
    assert monotonic([42]) == True


def test_c18_r1():
    # [R1/fronteira] Lista com dois elementos crescentes retorna True (menor caso não trivial crescente)
    assert monotonic([1, 2]) == True


def test_c19_r1():
    # [R1/fronteira] Lista com dois elementos decrescentes retorna True
    assert monotonic([2, 1]) == True


def test_c20_r1():
    # [R1/fronteira] Lista com dois elementos iguais retorna True
    assert monotonic([5, 5]) == True


def test_c21_r1():
    # [R1/fronteira] Lista de dois elementos com quebra de monotonia impossível: a sequência de dois itens é sempre monotônica (limite inferior de não-monotonia não existe)
    assert monotonic([10, -10]) == True


def test_c22_r1():
    # [R1/fronteira] Lista com inversão apenas no último par (limite de três elementos) retorna False
    assert monotonic([1, 2, 1]) == False


def test_c23_r1():
    # [R1/fronteira] Lista com inversão apenas no primeiro par (limite de três elementos) retorna False
    assert monotonic([2, 1, 3]) == False


def test_c24_r1():
    # [R1/normal] Lista longa crescente com inteiros grandes retorna True
    assert monotonic([1, 10, 100, 1000, 10000, 100000, 1000000]) == True


def test_c25_r1():
    # [R1/normal] Lista com repetições em platô seguido de queda retorna False
    assert monotonic([1, 1, 2, 2, 1]) == False


def test_c26_r1():
    # [R1/invalida] Entrada não-lista (inteiro) não é tratada pelas regras: a função deve falhar ao iterar sobre um int
    with pytest.raises(TypeError):
        monotonic(5)
