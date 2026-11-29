"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma apenas dos elementos de até dois dígitos entre os k primeiros
    r = add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos de até dois dígitos, k cobre toda a lista
    r = add_elements([1, 2, 3], 3)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c3_r1():
    # [R1/normal] Nenhum elemento com até dois dígitos entre os k primeiros
    r = add_elements([100, 200, 300], 3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Mistura de elementos de um, dois e três dígitos
    r = add_elements([5, 50, 500, 7, 70], 5)
    assert type(r).__name__ == 'int'
    assert r == 132


def test_c5_r1():
    # [R1/normal] Elementos além da posição k não devem ser somados mesmo que tenham até dois dígitos
    r = add_elements([1, 2, 300, 4, 5], 2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Números negativos de até dois dígitos entre os k primeiros
    r = add_elements([-5, -12, 100], 2)
    assert type(r).__name__ == 'int'
    assert r == -17


def test_c7_r1():
    # [R1/normal] Zero conta como elemento de um dígito
    r = add_elements([0, 9, 99, 100], 4)
    assert type(r).__name__ == 'int'
    assert r == 108


def test_c8_r1():
    # [R1/normal] Lista de um único elemento de dois dígitos
    r = add_elements([42], 1)
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c9_r1():
    # [R1/normal] Lista de um único elemento de três dígitos
    r = add_elements([123], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Elementos negativos de três dígitos são excluídos
    r = add_elements([-100, 5, -999], 3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c11_r1():
    # [R1/normal] Soma de elementos de dois dígitos repetidos
    r = add_elements([10, 10, 10], 3)
    assert type(r).__name__ == 'int'
    assert r == 30


def test_c12_r1():
    # [R1/normal] Apenas o primeiro elemento é considerado com k=1
    r = add_elements([7, 8, 9], 1)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c13_r1():
    # [R1/fronteira] Limite inferior de k: k=1 com primeiro elemento fora do critério
    r = add_elements([500, 6], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Limite superior de k: k = len(arr) com todos os elementos válidos
    r = add_elements([11, 22], 2)
    assert type(r).__name__ == 'int'
    assert r == 33


def test_c15_r1():
    # [R1/fronteira] Limite de dígitos: 99 incluído e 100 excluído na mesma lista
    r = add_elements([99, 100], 2)
    assert type(r).__name__ == 'int'
    assert r == 99


def test_c16_r1():
    # [R1/fronteira] Limite de dígitos negativos: -99 incluído e -100 excluído
    r = add_elements([-99, -100], 2)
    assert type(r).__name__ == 'int'
    assert r == -99


def test_c17_r1():
    # [R1/fronteira] Limite de tamanho: lista de tamanho 1 com k=1
    r = add_elements([3], 1)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c18_r1():
    # [R1/fronteira] Limite inferior de dígitos: 9 incluído, 10 incluído (ambos têm até dois dígitos)
    r = add_elements([9, 10], 2)
    assert type(r).__name__ == 'int'
    assert r == 19


def test_c19_r1():
    # [R1/invalida] k igual a zero está fora do domínio das restrições
    r = add_elements([1, 2, 3], 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/invalida] k maior que len(arr) está fora do domínio das restrições
    r = add_elements([1, 2, 3], 5)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c21_r1():
    # [R1/invalida] Lista vazia viola a restrição de lista não vazia
    r = add_elements([], 1)
    assert type(r).__name__ == 'int'
    assert r == 0
