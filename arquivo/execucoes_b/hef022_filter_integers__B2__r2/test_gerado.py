"""Testes gerados pela condição B2 (agente v2) para hef022_filter_integers."""

import math

import pytest

from alvo import filter_integers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: strings e float são descartados, apenas o inteiro é mantido
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lista mista com inteiros, string, dict e lista vazia; só os inteiros permanecem
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista vazia de entrada devolve lista vazia
    assert filter_integers([]) == []


def test_c4_r1():
    # [R1/normal] Lista somente com inteiros é devolvida inteira e na mesma ordem
    assert filter_integers([10, 20, 30]) == [10, 20, 30]


def test_c5_r1():
    # [R1/normal] Lista sem nenhum inteiro (apenas strings) devolve lista vazia
    assert filter_integers(['a', 'b', 'c']) == []


def test_c6_r1():
    # [R1/normal] Lista sem inteiros composta apenas por floats devolve lista vazia
    assert filter_integers([1.5, 2.0, 3.25]) == []


def test_c7_r1():
    # [R1/normal] Preserva a ordem original dos inteiros em meio a outros valores
    assert filter_integers([5, 'x', 2, None, 9, 'y', 1]) == [5, 2, 9, 1]


def test_c8_r1():
    # [R1/normal] Inteiros repetidos são mantidos (sem deduplicação)
    assert filter_integers([4, 4, 'a', 4]) == [4, 4, 4]


def test_c9_r1():
    # [R1/normal] Inteiros negativos são inteiros e devem ser mantidos
    assert filter_integers([-1, 'a', -20, 0.5]) == [-1, -20]


def test_c10_r1():
    # [R1/fronteira] Zero é inteiro e deve ser mantido
    assert filter_integers([0, '0', 0.0]) == [0]


def test_c11_r1():
    # [R1/fronteira] Inteiro de grande magnitude (10**30) é inteiro e deve ser mantido
    assert filter_integers([10**30, 'z']) == [10**30]


def test_c12_r1():
    # [R1/fronteira] Inteiro negativo de grande magnitude é mantido
    assert filter_integers([-10**30, 1]) == [-10**30, 1]


def test_c13_r1():
    # [R1/fronteira] Float inf não é inteiro e deve ser descartado
    assert filter_integers([float('inf'), 7]) == [7]


def test_c14_r1():
    # [R1/fronteira] Float 1.0 (com valor inteiro) não é int e deve ser descartado
    assert filter_integers([1.0, 2]) == [2]


def test_c15_r1():
    # [R1/fronteira] Booleano True não é tratado como inteiro pela especificação e deve ser descartado
    assert filter_integers([True, False, 3]) == [3]


def test_c16_r1():
    # [R1/fronteira] Lista contendo apenas booleanos devolve lista vazia
    assert filter_integers([True, False]) == []


def test_c17_r1():
    # [R1/normal] Valor None é descartado
    assert filter_integers([None, 8, None]) == [8]


def test_c18_r1():
    # [R1/normal] Tuplas, sets e dicionários são descartados, mantendo apenas inteiros
    assert filter_integers([(1, 2), {3}, {'k': 4}, 5]) == [5]


def test_c19_r1():
    # [R1/normal] Número complexo não é inteiro e deve ser descartado
    assert filter_integers([1+2j, 6]) == [6]


def test_c20_r1():
    # [R1/normal] Bytes não são inteiros e devem ser descartados
    assert filter_integers([b'12', 9]) == [9]


def test_c21_r1():
    # [R1/normal] Strings numéricas ('10') não são inteiros e devem ser descartadas
    assert filter_integers(['10', '20', 30]) == [30]


def test_c22_r1():
    # [R1/normal] Lista com um único inteiro devolve lista com esse inteiro
    assert filter_integers([42]) == [42]


def test_c23_r1():
    # [R1/normal] Lista com um único valor não inteiro devolve lista vazia
    assert filter_integers(['x']) == []
