"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    r = filter_by_prefix([], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] Filtragem básica: mantém apenas strings que começam com o prefixo
    r = filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string começa com o prefixo, resultado vazio
    r = filter_by_prefix(['bcd', 'cde'], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Todas as strings começam com o prefixo
    r = filter_by_prefix(['ab', 'abc', 'abd'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abc', 'abd']


def test_c5_r1():
    # [R1/normal] Prefixo de múltiplos caracteres
    r = filter_by_prefix(['abc', 'abd', 'ac', 'b'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'abd']


def test_c6_r1():
    # [R1/normal] Prefixo que aparece no meio da string não deve casar
    r = filter_by_prefix(['xab', 'abx', 'ab'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['abx', 'ab']


def test_c7_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas no prefixo
    r = filter_by_prefix(['Abc', 'abc', 'ABC'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c8_r1():
    # [R1/normal] Preserva a ordem original dos elementos filtrados
    r = filter_by_prefix(['ba', 'ab', 'ac', 'aa'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ac', 'aa']


def test_c9_r1():
    # [R1/normal] Preserva duplicatas que satisfazem o prefixo
    r = filter_by_prefix(['ab', 'ab', 'b', 'ab'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab', 'ab']


def test_c10_r1():
    # [R1/normal] Lista com um único elemento que casa
    r = filter_by_prefix(['xyz'], 'x')
    assert type(r).__name__ == 'list'
    assert r == ['xyz']


def test_c11_r1():
    # [R1/normal] Lista com um único elemento que não casa
    r = filter_by_prefix(['xyz'], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Prefixo vazio: toda string começa com a string vazia
    r = filter_by_prefix(['a', 'b', 'c'], '')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c13_r1():
    # [R1/fronteira] String vazia na lista com prefixo não vazio não casa
    r = filter_by_prefix(['', 'a', 'ab'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ab']


def test_c14_r1():
    # [R1/fronteira] String vazia na lista com prefixo vazio casa
    r = filter_by_prefix(['', 'a'], '')
    assert type(r).__name__ == 'list'
    assert r == ['', 'a']


def test_c15_r1():
    # [R1/fronteira] Prefixo igual à string inteira casa (limite de igualdade)
    r = filter_by_prefix(['abc', 'ab'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c16_r1():
    # [R1/fronteira] Prefixo mais longo que a string não casa
    r = filter_by_prefix(['ab', 'abc'], 'abcd')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] Prefixo de um caractere: uma letra diferente no último caractere não casa
    r = filter_by_prefix(['ab', 'ac'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c18_r1():
    # [R1/fronteira] Prefixo de tamanho n-1 em string de tamanho n casa
    r = filter_by_prefix(['abcd'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == ['abcd']


def test_c19_r1():
    # [R1/normal] Strings com caracteres especiais e espaços
    r = filter_by_prefix(['a b', ' ab', 'a-c'], 'a ')
    assert type(r).__name__ == 'list'
    assert r == ['a b']


def test_c20_r1():
    # [R1/normal] Strings com dígitos como prefixo
    r = filter_by_prefix(['123', '12', '21', '1'], '12')
    assert type(r).__name__ == 'list'
    assert r == ['123', '12']


def test_c21_r1():
    # [R1/normal] Lista mista de tamanhos com prefixo de tamanho dois
    r = filter_by_prefix(['a', 'ab', 'abc', 'b', 'ba'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abc']
