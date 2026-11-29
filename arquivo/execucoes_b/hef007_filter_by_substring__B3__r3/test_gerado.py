"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef007_filter_by_substring."""

import math

import pytest

from alvo import filter_by_substring


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    r = filter_by_substring([], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: filtra strings que contêm 'a'
    r = filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém a substring, retorna lista vazia
    r = filter_by_substring(['xyz', 'qwe', 'rty'], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm a substring, todas são retornadas
    r = filter_by_substring(['a', 'ba', 'aa'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ba', 'aa']


def test_c5_r1():
    # [R1/normal] Substring com múltiplos caracteres
    r = filter_by_substring(['hello', 'help', 'world', 'shell'], 'he')
    assert type(r).__name__ == 'list'
    assert r == ['hello', 'help', 'shell']


def test_c6_r1():
    # [R1/normal] Distinção entre maiúsculas e minúsculas: 'A' não casa com 'a'
    r = filter_by_substring(['Abc', 'abc', 'ABC'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c7_r1():
    # [R1/normal] Preserva a ordem original dos elementos filtrados
    r = filter_by_substring(['zaz', 'b', 'ma', 'a'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['zaz', 'ma', 'a']


def test_c8_r1():
    # [R1/normal] Substring no meio da string
    r = filter_by_substring(['xabx', 'xyz', 'bab'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['xabx', 'bab']


def test_c9_r1():
    # [R1/normal] Substring no início e no fim da string
    r = filter_by_substring(['abcd', 'xcdab', 'mmm'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['abcd', 'xcdab']


def test_c10_r1():
    # [R1/normal] Lista com um único elemento que casa
    r = filter_by_substring(['banana'], 'nan')
    assert type(r).__name__ == 'list'
    assert r == ['banana']


def test_c11_r1():
    # [R1/normal] Lista com um único elemento que não casa
    r = filter_by_substring(['banana'], 'z')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/normal] Elementos duplicados são mantidos quando casam
    r = filter_by_substring(['aa', 'aa', 'b'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'aa']


def test_c13_r1():
    # [R1/fronteira] Substring vazia: toda string contém a substring vazia
    r = filter_by_substring(['abc', '', 'x'], '')
    assert type(r).__name__ == 'list'
    assert r == ['abc', '', 'x']


def test_c14_r1():
    # [R1/fronteira] String vazia dentro da lista não contém substring não vazia
    r = filter_by_substring(['', 'a', 'ba'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ba']


def test_c15_r1():
    # [R1/fronteira] Substring mais longa que a string não casa
    r = filter_by_substring(['ab', 'abcdef'], 'abcde')
    assert type(r).__name__ == 'list'
    assert r == ['abcdef']


def test_c16_r1():
    # [R1/fronteira] Substring igual à string inteira casa
    r = filter_by_substring(['abc', 'abd'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c17_r1():
    # [R1/fronteira] Lista vazia com substring vazia retorna lista vazia
    r = filter_by_substring([], '')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/fronteira] Strings de um caractere: casamento exato versus não casamento
    r = filter_by_substring(['a', 'b', 'c'], 'b')
    assert type(r).__name__ == 'list'
    assert r == ['b']


def test_c19_r1():
    # [R1/normal] Caracteres especiais tratados literalmente (ponto não é curinga)
    r = filter_by_substring(['a.c', 'abc'], '.')
    assert type(r).__name__ == 'list'
    assert r == ['a.c']


def test_c20_r1():
    # [R1/normal] Espaços fazem parte da substring
    r = filter_by_substring(['a b', 'ab', 'a  b'], 'a b')
    assert type(r).__name__ == 'list'
    assert r == ['a b']


def test_c21_r1():
    # [R1/normal] Entrada com strings unicode
    r = filter_by_substring(['çã', 'ção', 'xyz'], 'çã')
    assert type(r).__name__ == 'list'
    assert r == ['çã', 'ção']
