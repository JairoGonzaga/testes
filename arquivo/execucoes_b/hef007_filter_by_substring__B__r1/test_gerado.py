"""Testes gerados pela condição B (agente) para hef007_filter_by_substring."""

import math

import pytest

from alvo import filter_by_substring


def test_c1_r1():
    # [R1/normal] Lista vazia de entrada retorna lista vazia, independentemente do substring
    assert filter_by_substring([], 'a') == []


def test_c2_r1():
    # [R1/normal] Filtra mantendo apenas as strings que contêm o substring, preservando a ordem original (exemplo da docstring)
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém o substring: retorna lista vazia
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm o substring: retorna todas, na mesma ordem
    assert filter_by_substring(['xa', 'ab', 'cad'], 'a') == ['xa', 'ab', 'cad']


def test_c5_r1():
    # [R1/normal] Substring com múltiplos caracteres é verificado como sequência contígua (inclusão de substring, não de caracteres isolados)
    assert filter_by_substring(['abcd', 'acbd', 'xbcy'], 'bc') == ['abcd', 'xbcy']


def test_c6_r1():
    # [R1/fronteira] Substring vazio está contido em qualquer string, logo todas as strings são retornadas
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c7_r1():
    # [R1/fronteira] String vazia dentro da lista só é incluída quando o substring também é vazio
    assert filter_by_substring(['', 'a', 'ba'], 'a') == ['a', 'ba']


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento que contém o substring
    assert filter_by_substring(['hello'], 'ell') == ['hello']


def test_c9_r1():
    # [R1/fronteira] Lista com um único elemento que não contém o substring
    assert filter_by_substring(['hello'], 'xyz') == []


def test_c10_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas: a busca é por correspondência exata de caracteres
    assert filter_by_substring(['Abc', 'abc'], 'a') == ['abc']


def test_c11_r1():
    # [R1/normal] Substring presente no fim da string é encontrado
    assert filter_by_substring(['xyz', 'abz'], 'z') == ['xyz', 'abz']


def test_c12_r1():
    # [R1/normal] Substring igual à string inteira é considerado contido
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']
