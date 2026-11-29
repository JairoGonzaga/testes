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
    r = filter_by_prefix(['ab', 'abc', 'abd'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abc', 'abd']


def test_c5_r1():
    # [R1/normal] prefixo multi-caractere filtra corretamente
    r = filter_by_prefix(['apple', 'apricot', 'banana', 'app'], 'ap')
    assert type(r).__name__ == 'list'
    assert r == ['apple', 'apricot', 'app']


def test_c6_r1():
    # [R1/normal] preserva a ordem original dos elementos
    r = filter_by_prefix(['xa', 'ab', 'ac', 'ya', 'ad'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ac', 'ad']


def test_c7_r1():
    # [R1/normal] diferença de maiúsculas/minúsculas afeta o casamento do prefixo
    r = filter_by_prefix(['Apple', 'apple', 'APPLE'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['apple']


def test_c8_r1():
    # [R1/normal] prefixo presente no meio da string não conta
    r = filter_by_prefix(['banana', 'cabana', 'a'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c9_r1():
    # [R1/normal] strings duplicadas que casam são mantidas
    r = filter_by_prefix(['ab', 'ab', 'cd'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab']


def test_c10_r1():
    # [R1/normal] chamada com argumentos nomeados
    r = filter_by_prefix(strings=['abc', 'bcd', 'array'], prefix='a')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'array']


def test_c11_r1():
    # [R1/fronteira] prefixo vazio: todas as strings começam com ''
    r = filter_by_prefix(['abc', 'bcd', ''], '')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'bcd', '']


def test_c12_r1():
    # [R1/fronteira] string vazia só casa com prefixo vazio
    r = filter_by_prefix(['', 'a'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c13_r1():
    # [R1/fronteira] prefixo igual à string inteira casa
    r = filter_by_prefix(['abc', 'ab'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c14_r1():
    # [R1/fronteira] prefixo mais longo que a string não casa
    r = filter_by_prefix(['ab', 'abc'], 'abcd')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] um caractere a mais no prefixo deixa de casar
    r = filter_by_prefix(['ab', 'abc'], 'abx')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/fronteira] lista com um único elemento que casa
    r = filter_by_prefix(['a'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c17_r1():
    # [R1/fronteira] lista com um único elemento que não casa
    r = filter_by_prefix(['b'], 'a')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/fronteira] caracteres não ASCII como prefixo
    r = filter_by_prefix(['éclair', 'eco', 'abc'], 'é')
    assert type(r).__name__ == 'list'
    assert r == ['éclair']
