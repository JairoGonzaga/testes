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
    # [R1/normal] Exemplo da docstring: filtra strings contendo 'a'
    r = filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém a substring, retorna lista vazia
    r = filter_by_substring(['abc', 'bcd', 'cde'], 'z')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm a substring
    r = filter_by_substring(['ab', 'cab', 'xaby'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cab', 'xaby']


def test_c5_r1():
    # [R1/normal] Substring com mais de um caractere, apenas algumas strings correspondem
    r = filter_by_substring(['hello', 'help', 'world'], 'hel')
    assert type(r).__name__ == 'list'
    assert r == ['hello', 'help']


def test_c6_r1():
    # [R1/normal] Preserva a ordem original das strings no resultado
    r = filter_by_substring(['zeta', 'alpha', 'beta', 'salt'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['zeta', 'alpha', 'beta', 'salt']


def test_c7_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas é respeitada
    r = filter_by_substring(['Abc', 'abc', 'ABC'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c8_r1():
    # [R1/normal] Lista com uma única string que contém a substring
    r = filter_by_substring(['banana'], 'nan')
    assert type(r).__name__ == 'list'
    assert r == ['banana']


def test_c9_r1():
    # [R1/normal] Lista com uma única string que não contém a substring
    r = filter_by_substring(['banana'], 'x')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c10_r1():
    # [R1/normal] Strings duplicadas são mantidas no resultado
    r = filter_by_substring(['aa', 'bb', 'aa'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'aa']


def test_c11_r1():
    # [R1/fronteira] Substring vazia: toda string contém a substring vazia
    r = filter_by_substring(['abc', '', 'x'], '')
    assert type(r).__name__ == 'list'
    assert r == ['abc', '', 'x']


def test_c12_r1():
    # [R1/fronteira] Lista vazia com substring vazia retorna lista vazia
    r = filter_by_substring([], '')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] String vazia dentro da lista com substring não vazia não é retornada
    r = filter_by_substring(['', 'a'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c14_r1():
    # [R1/fronteira] Substring igual à string inteira
    r = filter_by_substring(['abc', 'abd'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c15_r1():
    # [R1/fronteira] Substring maior que a string não é encontrada
    r = filter_by_substring(['ab', 'abc'], 'abcd')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] Substring no início da string
    r = filter_by_substring(['abcd', 'xbcd'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['abcd']


def test_c17_r1():
    # [R1/fronteira] Substring no final da string
    r = filter_by_substring(['abcd', 'abxy'], 'cd')
    assert type(r).__name__ == 'list'
    assert r == ['abcd']


def test_c18_r1():
    # [R1/fronteira] Caractere especial e espaço como substring
    r = filter_by_substring(['a b', 'ab', 'a-b'], ' ')
    assert type(r).__name__ == 'list'
    assert r == ['a b']


def test_c19_r1():
    # [R1/fronteira] Substring ocorre mais de uma vez na mesma string
    r = filter_by_substring(['aaa', 'b'], 'aa')
    assert type(r).__name__ == 'list'
    assert r == ['aaa']
