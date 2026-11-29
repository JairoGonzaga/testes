"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de 3 elementos, nenhum índice ajustado (apenas índice 0 é divisível por 3 e já está ordenado)
    r = sort_third([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: índices 0, 3 e 6 são ordenados entre si, demais preservados
    r = sort_third([5, 6, 3, 4, 8, 9, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/normal] Índices múltiplos de 3 (0, 3) com valores fora de ordem; posições 1 e 2 devem permanecer
    r = sort_third([9, 1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 1, 2, 9]


def test_c4_r1():
    # [R1/normal] Lista de tamanho 4 com índices 0 e 3 a ordenar; índices 1 e 2 intactos
    r = sort_third([4, 7, 8, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 8, 4]


def test_c5_r1():
    # [R1/normal] Índices divisíveis por 3 já em ordem crescente: resultado deve ser idêntico à entrada
    r = sort_third([1, 9, 9, 2, 8, 8, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 9, 2, 8, 8, 3]


def test_c6_r1():
    # [R1/normal] Índices divisíveis por 3 em ordem decrescente, com demais posições diferentes
    r = sort_third([7, 0, 0, 5, 0, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 0, 5, 0, 0, 7]


def test_c7_r1():
    # [R1/normal] Valores repetidos nas posições múltiplas de 3
    r = sort_third([3, 1, 3, 2, 3, 0])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 3, 3, 3, 0]


def test_c8_r1():
    # [R1/normal] Valores negativos nas posições múltiplas de 3
    r = sort_third([-1, 4, 2, -5, 6, 0])
    assert type(r).__name__ == 'list'
    assert r == [-5, 4, 2, -1, 6, 0]


def test_c9_r1():
    # [R1/normal] Lista com valores float nas posições múltiplas de 3
    r = sort_third([2.5, 1, 1, 0.5, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1, 1, 2.5, 2, 2], rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/fronteira] Lista com um único elemento (apenas índice 0, divisível por 3)
    r = sort_third([5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c11_r1():
    # [R1/fronteira] Lista com dois elementos (somente índice 0 é múltiplo de 3)
    r = sort_third([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c12_r1():
    # [R1/fronteira] Lista com três elementos, último índice (2) não é múltiplo de 3 e deve permanecer
    r = sort_third([3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 2, 1]


def test_c13_r1():
    # [R1/fronteira] Lista vazia: não há índices a ordenar
    r = sort_third([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Tamanho 6: último índice múltiplo de 3 é o 3; o índice 5 não deve ser alterado
    r = sort_third([6, 5, 4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 4, 6, 2, 1]


def test_c15_r1():
    # [R1/fronteira] Tamanho 7: índice 6 (múltiplo de 3) entra na ordenação junto com 0 e 3
    r = sort_third([9, 8, 7, 6, 5, 4, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 8, 7, 6, 5, 4, 9]


def test_c16_r1():
    # [R1/fronteira] Tamanho 8: índices 0,3,6 ordenados; índice 7 não é múltiplo de 3
    r = sort_third([8, 1, 1, 7, 1, 1, 6, 5])
    assert type(r).__name__ == 'list'
    assert r == [6, 1, 1, 7, 1, 1, 8, 5]


def test_c17_r1():
    # [R1/normal] Lista com todos os valores iguais: resultado deve ser igual à entrada
    r = sort_third([4, 4, 4, 4, 4, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4, 4, 4, 4]


def test_c18_r1():
    # [R1/normal] Valores grandes nas posições múltiplas de 3 para verificar ordenação numérica
    r = sort_third([100, 2, 3, 1, 4, 5, 50])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 50, 4, 5, 100]


def test_c19_r1():
    # [R1/normal] Lista de strings curtas: posições múltiplas de 3 devem ser ordenadas lexicograficamente
    r = sort_third(['c', 'x', 'y', 'a', 'z', 'w', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'x', 'y', 'b', 'z', 'w', 'c']
