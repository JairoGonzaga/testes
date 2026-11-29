"""Testes gerados pela condição B (agente) para hef007_filter_by_substring."""

import math

import pytest

from alvo import filter_by_substring


def test_c1_r1():
    # [R1/normal] Lista vazia de entrada deve retornar lista vazia, independentemente do substring
    assert filter_by_substring([], 'a') == []


def test_c2_r1():
    # [R1/normal] Filtra apenas as strings que contêm o substring, preservando a ordem original
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém o substring: deve retornar lista vazia
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm o substring: deve retornar todas, na mesma ordem
    assert filter_by_substring(['a', 'ba', 'cab'], 'a') == ['a', 'ba', 'cab']


def test_c5_r1():
    # [R1/normal] Substring pode ocorrer em qualquer posição da string (início, meio, fim)
    assert filter_by_substring(['xabc', 'abcx', 'xaby', 'xyz'], 'ab') == ['xabc', 'abcx', 'xaby']


def test_c6_r1():
    # [R1/normal] A comparação é por substring exato: diferença de maiúsculas/minúsculas não casa
    assert filter_by_substring(['Abc', 'abc'], 'a') == ['abc']


def test_c7_r1():
    # [R1/fronteira] Substring vazio está contido em qualquer string, então todas as strings devem ser retornadas
    assert filter_by_substring(['abc', '', 'x'], '') == ['abc', '', 'x']


def test_c8_r1():
    # [R1/fronteira] String vazia dentro da lista só é selecionada se o substring for vazio
    assert filter_by_substring(['', 'a', 'b'], 'a') == ['a']


def test_c9_r1():
    # [R1/fronteira] Substring igual à string inteira deve selecioná-la
    assert filter_by_substring(['abc', 'ab'], 'abc') == ['abc']


def test_c10_r1():
    # [R1/fronteira] Substring maior que a string não pode estar contido nela
    assert filter_by_substring(['ab', 'abc'], 'abcd') == []


def test_c11_r1():
    # [R1/fronteira] Lista com uma única string que contém o substring
    assert filter_by_substring(['hello'], 'ell') == ['hello']


def test_c12_r1():
    # [R1/fronteira] Strings repetidas na entrada devem aparecer repetidas no resultado, na mesma ordem
    assert filter_by_substring(['aa', 'b', 'aa'], 'a') == ['aa', 'aa']
