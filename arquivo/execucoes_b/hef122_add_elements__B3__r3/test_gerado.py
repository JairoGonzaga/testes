"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos elementos de até dois dígitos entre os k primeiros
    r = add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos têm até dois dígitos e k cobre a lista inteira
    r = add_elements([1, 2, 3], 3)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c3_r1():
    # [R1/normal] Nenhum dos k primeiros elementos tem até dois dígitos (todos com três dígitos)
    r = add_elements([100, 200, 300], 2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Mistura de elementos de um, dois e três dígitos dentro dos k primeiros
    r = add_elements([5, 50, 500, 7], 3)
    assert type(r).__name__ == 'int'
    assert r == 55


def test_c5_r1():
    # [R1/normal] Elementos fora da janela de k não devem ser somados mesmo que tenham até dois dígitos
    r = add_elements([1, 2, 3, 4, 5], 2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Negativos com até dois dígitos (ex.: -9 tem um dígito em módulo)
    r = add_elements([-9, -10, -100, 4], 4)
    assert type(r).__name__ == 'int'
    assert r == -15


def test_c7_r1():
    # [R1/normal] Zero é um elemento de um dígito e deve ser somado
    r = add_elements([0, 0, 5], 3)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Lista de tamanho 1 com k=1 e elemento de dois dígitos
    r = add_elements([42], 1)
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c9_r1():
    # [R1/normal] Lista de tamanho 1 com k=1 e elemento de três dígitos (resultado zero)
    r = add_elements([123], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Soma de elementos repetidos dentro da janela
    r = add_elements([7, 7, 7, 7], 4)
    assert type(r).__name__ == 'int'
    assert r == 28


def test_c11_r1():
    # [R1/fronteira] Limite superior de dois dígitos: 99 incluído e 100 excluído
    r = add_elements([99, 100, 1], 3)
    assert type(r).__name__ == 'int'
    assert r == 100


def test_c12_r1():
    # [R1/fronteira] Limite inferior de dois dígitos: 10 incluído e 9 incluído
    r = add_elements([10, 9, 8], 3)
    assert type(r).__name__ == 'int'
    assert r == 27


def test_c13_r1():
    # [R1/fronteira] Limite negativo: -99 incluído e -100 excluído
    r = add_elements([-99, -100], 2)
    assert type(r).__name__ == 'int'
    assert r == -99


def test_c14_r1():
    # [R1/fronteira] k=1 com primeiro elemento de um dígito; apenas o primeiro elemento é considerado
    r = add_elements([3, 50, 60], 1)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c15_r1():
    # [R1/fronteira] k igual ao limite inferior (1) com primeiro elemento de três dígitos
    r = add_elements([500, 1, 2], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] k igual ao tamanho da lista (limite superior de k) com elementos mistos
    r = add_elements([1, 100, 10, 1000], 4)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c17_r1():
    # [R1/fronteira] len(arr)=100 (limite superior do tamanho) com k=100, todos elementos de um dígito
    r = add_elements([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 100)
    assert type(r).__name__ == 'int'
    assert r == 100


def test_c18_r1():
    # [R1/fronteira] len(arr)=1 com k=1 (limite mínimo de tamanho e de k) com elemento de um dígito
    r = add_elements([9], 1)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c19_r1():
    # [R1/invalida] Lista vazia viola a restrição de lista não vazia (1 <= len(arr))
    r = add_elements([], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/invalida] k igual a zero viola a restrição 1 <= k
    r = add_elements([1, 2, 3], 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/invalida] k maior que len(arr) viola a restrição k <= len(arr)
    r = add_elements([1, 2, 3], 4)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c22_r1():
    # [R1/invalida] k negativo viola a restrição 1 <= k
    r = add_elements([1, 2, 3], -1)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c23_r1():
    # [R1/invalida] len(arr)=101 viola a restrição len(arr) <= 100
    r = add_elements([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 1)
    assert type(r).__name__ == 'int'
    assert r == 1
