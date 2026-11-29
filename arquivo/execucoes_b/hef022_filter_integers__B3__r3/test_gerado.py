"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] lista mista com string, float e inteiro: apenas o inteiro deve permanecer
    r = filter_integers(['a', 3.14, 5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c2_r1():
    # [R1/normal] lista só de inteiros: todos devem ser mantidos na mesma ordem
    r = filter_integers([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] lista com inteiros e tipos não inteiros (str, dict, list): só inteiros são mantidos
    r = filter_integers([1, 2, 3, 'abc', {}, []])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] lista sem nenhum inteiro (apenas strings e floats): resultado deve ser vazio
    r = filter_integers(['x', 'y', 1.5, 2.25])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] lista vazia: resultado deve ser lista vazia
    r = filter_integers([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/normal] inteiros repetidos devem ser preservados (filtro não remove duplicatas)
    r = filter_integers([4, 4, 'a', 4])
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4]


def test_c7_r1():
    # [R1/normal] inteiros negativos são inteiros e devem ser mantidos
    r = filter_integers([-1, 0, 'z', -7])
    assert type(r).__name__ == 'list'
    assert r == [-1, 0, -7]


def test_c8_r1():
    # [R1/normal] zero é inteiro e deve ser mantido; strings e floats com valor zero não
    r = filter_integers([0, '0', 0.0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c9_r1():
    # [R1/normal] ordem original dos inteiros deve ser respeitada no resultado
    r = filter_integers([9, 'a', 2, None, 5])
    assert type(r).__name__ == 'list'
    assert r == [9, 2, 5]


def test_c10_r1():
    # [R1/normal] lista com inteiros e string numérica: apenas os inteiros são mantidos
    r = filter_integers([1, '2', 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c11_r1():
    # [R1/fronteira] lista com um único inteiro: resultado deve conter exatamente esse inteiro
    r = filter_integers([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c12_r1():
    # [R1/fronteira] lista com um único elemento não inteiro: resultado deve ser vazio
    r = filter_integers(['solo'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] inteiros -1 e 1 ao lado de floats 0.0 e 1.0: apenas os inteiros são mantidos
    r = filter_integers([-1, 1, 0.0, 1.0])
    assert type(r).__name__ == 'list'
    assert r == [-1, 1]


def test_c14_r1():
    # [R1/fronteira] inteiros grandes junto com string de mesmo valor: apenas o inteiro é mantido
    r = filter_integers([1000000, '1000000', 999999999])
    assert type(r).__name__ == 'list'
    assert r == [1000000, 999999999]


def test_c15_r1():
    # [R1/fronteira] primeiro e último elementos são inteiros, meio é string: bordas devem ser mantidas
    r = filter_integers([7, 'm', 8])
    assert type(r).__name__ == 'list'
    assert r == [7, 8]


def test_c16_r1():
    # [R1/invalida] valor None (não inteiro) em meio a inteiros: deve ser descartado
    r = filter_integers([1, None, 2])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c17_r1():
    # [R1/invalida] tupla dentro da lista (não é inteiro): deve ser descartada
    r = filter_integers([3, (1, 2), 4])
    assert type(r).__name__ == 'list'
    assert r == [3, 4]


def test_c18_r1():
    # [R1/invalida] set dentro da lista (não é inteiro): deve ser descartado
    r = filter_integers([5, {1, 2}, 6])
    assert type(r).__name__ == 'list'
    assert r == [5, 6]


def test_c19_r1():
    # [R1/invalida] float inf e nan (não inteiros) devem ser descartados
    r = filter_integers([float('inf'), 10, float('nan')])
    assert type(r).__name__ == 'list'
    assert r == [10]


def test_c20_r1():
    # [R1/invalida] bytes e str numéricas não são inteiros: devem ser descartadas
    r = filter_integers([b'12', '12', 12])
    assert type(r).__name__ == 'list'
    assert r == [12]


def test_c21_r1():
    # [R1/invalida] lista aninhada contendo inteiros não deve ter seus inteiros internos promovidos ao nível superior
    r = filter_integers([[1, 2], 3])
    assert type(r).__name__ == 'list'
    assert r == [3]
