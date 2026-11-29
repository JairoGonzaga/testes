"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: duplicatas removidas e lista ordenada
    r = unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    assert type(r).__name__ == 'list'
    assert r == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/normal] Lista já ordenada e sem duplicatas deve permanecer igual
    r = unique([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente sem duplicatas deve ser reordenada crescentemente
    r = unique([3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Todos os elementos iguais devem resultar em um único elemento
    r = unique([7, 7, 7, 7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/normal] Elementos repetidos não consecutivos devem ser removidos
    r = unique([2, 1, 2, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c6_r1():
    # [R1/normal] Números negativos devem ser tratados e ordenados corretamente
    r = unique([-1, -3, -1, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [-3, -1, 0, 2]


def test_c7_r1():
    # [R1/normal] Zero deve ser incluído como elemento válido e ordenado
    r = unique([0, 0, 1, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1]


def test_c8_r1():
    # [R1/normal] Strings devem ser ordenadas lexicograficamente sem duplicatas
    r = unique(['b', 'a', 'b', 'c', 'a'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c9_r1():
    # [R1/normal] Maiúsculas e minúsculas são elementos distintos na ordenação
    r = unique(['a', 'A', 'a'])
    assert type(r).__name__ == 'list'
    assert r == ['A', 'a']


def test_c10_r1():
    # [R1/normal] Valores float devem ser deduplicados e ordenados
    r = unique([2.5, 1.0, 2.5, 0.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 1.0, 2.5], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Duplicatas em posições extremas (início e fim) devem ser removidas
    r = unique([4, 9, 1, 9, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 9]


def test_c12_r1():
    # [R1/normal] Valor grande aparece no meio da lista e deve ficar após os menores
    r = unique([100, 5, 100, 50])
    assert type(r).__name__ == 'list'
    assert r == [5, 50, 100]


def test_c13_r1():
    # [R1/fronteira] Lista com apenas um elemento deve retornar esse elemento
    r = unique([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c14_r1():
    # [R1/fronteira] Lista vazia é o limite inferior de tamanho e deve retornar lista vazia
    r = unique([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Dois elementos distintos em ordem inversa
    r = unique([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c16_r1():
    # [R1/fronteira] Dois elementos iguais devem resultar em um elemento
    r = unique([5, 5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c17_r1():
    # [R1/fronteira] Par de valores opostos (-1 e 1) ordenados corretamente
    r = unique([1, -1])
    assert type(r).__name__ == 'list'
    assert r == [-1, 1]


def test_c18_r1():
    # [R1/fronteira] Lista com exatamente duas ocorrências do mesmo valor junto de um valor distinto
    r = unique([3, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c20_r1():
    # [R1/normal] Entrada não é a lista original: a função não deve depender de ordem prévia para deduplicar
    r = unique([9, 1, 5, 1, 9, 5, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 5, 9]


def test_c21_r1():
    # [R1/normal] Lista com muitos elementos repetidos (padrão alternado) deve resultar apenas nos valores distintos ordenados
    r = unique([1, 2, 1, 2, 1, 2, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c22_r1():
    # [R1/normal] Números com mesmo valor numérico mas tipos mistos (1 e 1.0) são tratados como iguais pelo operador de igualdade
    r = unique([1, 1.0, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]
