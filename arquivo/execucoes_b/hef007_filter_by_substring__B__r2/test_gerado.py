"""Testes gerados pela condição B (agente) para hef007_filter_by_substring."""

import math

import pytest

from alvo import filter_by_substring


def test_c1_r1():
    # [R1/normal] Lista vazia de entrada retorna lista vazia, independentemente do substring
    assert filter_by_substring([], 'a') == []


def test_c2_r1():
    # [R1/normal] Filtra mantendo apenas as strings que contêm o substring 'a', preservando a ordem original
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém o substring, retornando lista vazia
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm o substring, retornando todas na mesma ordem
    assert filter_by_substring(['abc', 'bacd', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_c5_r1():
    # [R1/normal] Correspondência é por substring (contém), não por igualdade ou prefixo: 'cd' aparece no meio de 'bacd'
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'cd') == ['bacd']


def test_c6_r1():
    # [R1/fronteira] Substring vazio é contido em toda string, logo todas as strings são retornadas
    assert filter_by_substring(['abc', '', 'x'], '') == ['abc', '', 'x']


def test_c7_r1():
    # [R1/fronteira] Lista de entrada com uma única string que contém o substring
    assert filter_by_substring(['abc'], 'b') == ['abc']


def test_c8_r1():
    # [R1/fronteira] Lista de entrada com uma única string que não contém o substring
    assert filter_by_substring(['abc'], 'z') == []


def test_c9_r1():
    # [R1/fronteira] Substring igual à string inteira deve casar
    assert filter_by_substring(['abc', 'xyz'], 'abc') == ['abc']


def test_c10_r1():
    # [R1/fronteira] Substring maior que a string não casa
    assert filter_by_substring(['ab'], 'abc') == []


def test_c11_r1():
    # [R1/normal] Comparação é sensível a maiúsculas e minúsculas: 'A' não casa com 'abc'
    assert filter_by_substring(['abc', 'ABC'], 'a') == ['abc']


def test_c12_r1():
    # [R1/normal] Strings duplicadas que casam são preservadas na saída
    assert filter_by_substring(['a', 'a', 'b'], 'a') == ['a', 'a']
