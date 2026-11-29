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
    # [R1/normal] Lista só de inteiros: todos devem ser mantidos na mesma ordem
    r = filter_integers([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista com strings, inteiros, dict e list: apenas inteiros são retidos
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
    # [R1/normal] Lista só de floats não contém inteiros e deve resultar em lista vazia
    r = filter_integers([1.5, 2.0, 3.25])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/normal] Inteiros repetidos devem ser preservados com suas repetições
    r = filter_integers([4, 4, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 2, 4]


def test_c8_r1():
    # [R1/normal] Ordem original dos inteiros deve ser preservada em lista não ordenada
    r = filter_integers([9, 1, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [9, 1, 5, 3]


def test_c9_r1():
    # [R1/normal] Inteiros negativos são inteiros e devem ser mantidos
    r = filter_integers([-1, 0, -7])
    assert type(r).__name__ == 'list'
    assert r == [-1, 0, -7]


def test_c10_r1():
    # [R1/normal] Zero é inteiro e deve ser mantido
    r = filter_integers([0, '0', 0.0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c11_r1():
    # [R1/fronteira] Valor booleano True é subclasse de int em Python; verifica tratamento da fronteira int/bool conforme a regra de 'integers'
    r = filter_integers([True, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c12_r1():
    # [R1/fronteira] Valor booleano False em lista com inteiros; verifica tratamento da fronteira int/bool
    r = filter_integers([False, 3])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c13_r1():
    # [R1/fronteira] Float com valor inteiro (2.0) não é inteiro e deve ser excluído, cruzando a fronteira int/float
    r = filter_integers([2.0, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c14_r1():
    # [R1/fronteira] Inteiro grande, fronteira de magnitude, deve ser mantido
    r = filter_integers([10000000000, 1])
    assert type(r).__name__ == 'list'
    assert r == [10000000000, 1]


def test_c15_r1():
    # [R1/fronteira] Inteiro de um dígito e inteiro de dois dígitos: ambos mantidos, fronteira de tamanho
    r = filter_integers([9, 10])
    assert type(r).__name__ == 'list'
    assert r == [9, 10]


def test_c16_r1():
    # [R1/fronteira] Lista com um único inteiro: fronteira de tamanho mínimo não vazio
    r = filter_integers([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c17_r1():
    # [R1/fronteira] Lista com um único não inteiro: resultado vazio na fronteira de tamanho
    r = filter_integers(['7'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/invalida] Dicionário e lista aninhados não são inteiros e devem ser descartados
    r = filter_integers([{}, [], {'a': 1}, [2]])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/invalida] None não é inteiro e deve ser descartado
    r = filter_integers([None, 4, None])
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c20_r1():
    # [R1/invalida] Números complexos e tuplas não são inteiros e devem ser descartados
    r = filter_integers([1+2j, (1, 2), 8])
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c21_r1():
    # [R1/invalida] Strings numéricas não são inteiros e devem ser descartadas
    r = filter_integers(['1', '22', 3])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c22_r1():
    # [R1/normal] Lista com inteiros em posições extremas e mistura de tipos: inteiros preservados em ordem
    r = filter_integers([5, 'x', 6.5, 7, {}, 8])
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 8]
