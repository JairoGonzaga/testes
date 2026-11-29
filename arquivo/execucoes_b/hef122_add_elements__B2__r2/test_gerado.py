"""Testes gerados pela condição B2 (agente v2) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos elementos de até dois dígitos entre os k primeiros (21 + 3)
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4) == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos dos k primeiros têm dois dígitos ou menos, soma total
    assert add_elements([1, 2, 3, 4, 5], 5) == 15


def test_c3_r1():
    # [R1/normal] Nenhum dos k primeiros tem até dois dígitos: resultado zero
    assert add_elements([111, 222, 333, 4444], 3) == 0


def test_c4_r1():
    # [R1/normal] Elementos além da posição k não entram na soma mesmo tendo até dois dígitos
    assert add_elements([1, 2, 100, 3, 4], 2) == 3


def test_c5_r1():
    # [R1/normal] Mistura de elementos válidos e inválidos nos k primeiros
    assert add_elements([5, 500, 15, 1500, 25], 5) == 45


def test_c6_r1():
    # [R1/normal] Elemento de exatamente dois dígitos (99) é incluído
    assert add_elements([99, 100], 2) == 99


def test_c7_r1():
    # [R1/fronteira] Limite superior de dois dígitos: 99 incluído e 100 (três dígitos) excluído
    assert add_elements([99, 100, 98], 3) == 197


def test_c8_r1():
    # [R1/fronteira] Limite inferior de dois dígitos: 10 incluído e 9 (um dígito) também incluído
    assert add_elements([10, 9], 2) == 19


def test_c9_r1():
    # [R1/fronteira] Um dígito apenas (9) incluído, zero incluído
    assert add_elements([0, 9], 2) == 9


def test_c10_r1():
    # [R1/fronteira] Limite de dois dígitos com valor 10 isolado
    assert add_elements([10], 1) == 10


def test_c11_r1():
    # [R1/fronteira] Limite de três dígitos: 100 excluído isoladamente
    assert add_elements([100], 1) == 0


def test_c12_r1():
    # [R1/fronteira] k = 1: apenas o primeiro elemento é considerado (válido)
    assert add_elements([7, 8, 9], 1) == 7


def test_c13_r1():
    # [R1/fronteira] k = 1: primeiro elemento com quatro dígitos gera zero mesmo havendo válidos depois
    assert add_elements([1000, 5, 6], 1) == 0


def test_c14_r1():
    # [R1/fronteira] k igual a len(arr): todos os elementos são considerados
    assert add_elements([1, 22, 333], 3) == 23


def test_c15_r1():
    # [R1/fronteira] Tamanho mínimo de arr (1 elemento) com k = 1 e elemento válido
    assert add_elements([42], 1) == 42


def test_c16_r1():
    # [R1/normal] Números negativos de até dois dígitos são considerados (-99 tem dois dígitos em valor absoluto)
    assert add_elements([-5, -99, -100, 3], 4) == -101


def test_c17_r1():
    # [R1/normal] Soma resultando em zero com elementos positivos e negativos válidos
    assert add_elements([10, -10, 5, -5], 4) == 0


def test_c18_r1():
    # [R1/normal] Tamanho máximo de arr (100 elementos) com todos válidos e k = 100
    assert add_elements([1]*100, 100) == 100


def test_c19_r1():
    # [R1/normal] Tamanho máximo de arr com todos inválidos resulta em zero
    assert add_elements([1000]*100, 100) == 0


def test_c20_r1():
    # [R1/normal] Valores grandes fora dos k primeiros não afetam o resultado
    assert add_elements([1, 2, 3, 4000, 5000, 6000], 3) == 6


def test_c21_r1():
    # [R1/normal] Posição k+1 com valor válido não é somada
    assert add_elements([1, 2, 3, 4], 3) == 6


def test_c22_r1():
    # [R1/invalida] k igual a zero está fora da restrição 1 <= k
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 0)


def test_c23_r1():
    # [R1/invalida] k maior que len(arr) está fora da restrição k <= len(arr)
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 4)


def test_c24_r1():
    # [R1/invalida] arr vazio está fora da restrição 1 <= len(arr)
    with pytest.raises(ValueError):
        add_elements([], 1)


def test_c25_r1():
    # [R1/invalida] k negativo está fora da restrição 1 <= k
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], -1)
