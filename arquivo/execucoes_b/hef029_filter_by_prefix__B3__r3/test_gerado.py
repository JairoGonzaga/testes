"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] lista vazia retorna lista vazia
    r = filter_by_prefix([], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] exemplo da docstring: filtra strings que começam com 'a'
    r = filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] nenhuma string começa com o prefixo
    r = filter_by_prefix(['bcd', 'cde'], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] todas as strings começam com o prefixo
    r = filter_by_prefix(['ab', 'abc', 'abd'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abc', 'abd']


def test_c5_r1():
    # [R1/normal] prefixo com mais de um caractere
    r = filter_by_prefix(['abc', 'abd', 'ac', 'b'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'abd']


def test_c6_r1():
    # [R1/normal] preserva a ordem original da lista
    r = filter_by_prefix(['zeta', 'alfa', 'ajuda', 'beta', 'abc'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['alfa', 'ajuda', 'abc']


def test_c7_r1():
    # [R1/normal] diferencia maiúsculas de minúsculas
    r = filter_by_prefix(['Abc', 'abc', 'ABC'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c8_r1():
    # [R1/normal] casamento apenas no início, não no meio da string
    r = filter_by_prefix(['banana', 'ana', 'anatomia'], 'an')
    assert type(r).__name__ == 'list'
    assert r == ['ana', 'anatomia']


def test_c9_r1():
    # [R1/normal] lista com uma única string que casa com o prefixo
    r = filter_by_prefix(['abc'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c10_r1():
    # [R1/normal] lista com uma única string que não casa com o prefixo
    r = filter_by_prefix(['abc'], 'b')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/normal] strings duplicadas que casam são mantidas
    r = filter_by_prefix(['aa', 'aa', 'b'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'aa']


def test_c12_r1():
    # [R1/fronteira] prefixo vazio: todas as strings começam com ''
    r = filter_by_prefix(['abc', 'b', ''], '')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'b', '']


def test_c13_r1():
    # [R1/fronteira] string idêntica ao prefixo casa com ele
    r = filter_by_prefix(['abc', 'ab'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c14_r1():
    # [R1/fronteira] prefixo mais longo que a string não casa
    r = filter_by_prefix(['ab', 'a'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] string vazia não casa com prefixo não vazio
    r = filter_by_prefix(['', 'a'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c16_r1():
    # [R1/fronteira] lista vazia com prefixo vazio
    r = filter_by_prefix([], '')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] prefixo de um caractere com string de um caractere igual
    r = filter_by_prefix(['a', 'b'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c18_r1():
    # [R1/normal] strings com caracteres especiais e espaços
    r = filter_by_prefix(['a b', ' ab', 'a-c', 'a_d'], 'a ')
    assert type(r).__name__ == 'list'
    assert r == ['a b']


def test_c19_r1():
    # [R1/normal] strings com dígitos como prefixo
    r = filter_by_prefix(['12a', '1b', '21', '123'], '12')
    assert type(r).__name__ == 'list'
    assert r == ['12a', '123']


def test_c20_r1():
    # [R1/normal] lista com muitas strings mistas e prefixo de dois caracteres
    r = filter_by_prefix(['ab', 'ac', 'ba', 'abx', 'aby', 'c', 'ad'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abx', 'aby']
