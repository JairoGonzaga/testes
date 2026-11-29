"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] Lista mista com string, float e inteiro: apenas o inteiro deve ser mantido
    r = filter_integers(['a', 3.14, 5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c2_r1():
    # [R1/normal] Lista somente de inteiros: todos devem ser mantidos na mesma ordem
    r = filter_integers([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista com strings, dict e list além de inteiros: descarta tudo que não é inteiro
    r = filter_integers([1, 2, 3, 'abc', {}, []])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Lista vazia deve resultar em lista vazia
    r = filter_integers([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Lista sem nenhum inteiro (apenas strings) deve resultar em lista vazia
    r = filter_integers(['x', 'y', 'z'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/normal] Lista somente de floats deve resultar em lista vazia
    r = filter_integers([1.5, 2.0, 3.25])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/normal] Inteiro único em lista com outros tipos é preservado
    r = filter_integers(['a', 7, None])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c8_r1():
    # [R1/normal] Inteiros repetidos devem ser mantidos todas as vezes que aparecem
    r = filter_integers([4, 4, '4', 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4]


def test_c9_r1():
    # [R1/normal] Inteiros negativos são inteiros e devem ser mantidos
    r = filter_integers([-1, 'a', -20, 0])
    assert type(r).__name__ == 'list'
    assert r == [-1, -20, 0]


def test_c10_r1():
    # [R1/fronteira] Zero é inteiro e deve ser mantido
    r = filter_integers([0, '0', 0.0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c11_r1():
    # [R1/fronteira] Inteiro negativo logo abaixo de zero (-1) é mantido e o float -1.0 é descartado
    r = filter_integers([-1, -1.0])
    assert type(r).__name__ == 'list'
    assert r == [-1]


def test_c12_r1():
    # [R1/fronteira] Um único elemento inteiro na lista é retornado como lista unitária
    r = filter_integers([9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c13_r1():
    # [R1/fronteira] Um único elemento não inteiro resulta em lista vazia
    r = filter_integers(['9'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Float com parte inteira 2.0 não é inteiro e deve ser descartado, enquanto 2 é mantido
    r = filter_integers([2.0, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c15_r1():
    # [R1/fronteira] Booleanos não são inteiros para a regra de filtragem: True e False devem ser descartados junto com inteiros válidos
    r = filter_integers([True, 1, False, 0])
    assert type(r).__name__ == 'list'
    assert r == [1, 0]


def test_c16_r1():
    # [R1/fronteira] Lista longa com muitos inteiros intercalados por não inteiros para verificar a ordem preservada
    r = filter_integers([1, 'a', 2, 3.0, 3, None, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c17_r1():
    # [R1/invalida] Elementos None, tuplas e sets não são inteiros e devem ser descartados
    r = filter_integers([None, (1, 2), {3}, 5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c18_r1():
    # [R1/invalida] Valor inf (float) não é inteiro e deve ser descartado
    r = filter_integers([float('inf'), 8])
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c19_r1():
    # [R1/invalida] Bytes e strings numéricas não são inteiros e devem ser descartadas
    r = filter_integers([b'5', '5', 5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c20_r1():
    # [R1/normal] Lista de inteiros grandes (fora de faixa pequena) deve ser mantida sem alteração de valor
    r = filter_integers([1000000, -1000000, 'x'])
    assert type(r).__name__ == 'list'
    assert r == [1000000, -1000000]


def test_c21_r1():
    # [R1/normal] Lista com apenas um tipo não inteiro misto (dict e list) resulta em lista vazia
    r = filter_integers([{}, [], {'a': 1}])
    assert type(r).__name__ == 'list'
    assert r == []
