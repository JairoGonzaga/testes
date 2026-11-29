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
    # [R1/normal] Exemplo da docstring: filtragem por 'a' em lista mista
    r = filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém a substring, resultado vazio
    r = filter_by_substring(['abc', 'bcd', 'cde'], 'z')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm a substring, todas são retornadas
    r = filter_by_substring(['aa', 'ba', 'ca'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'ba', 'ca']


def test_c5_r1():
    # [R1/normal] Substring com múltiplos caracteres
    r = filter_by_substring(['hello', 'help', 'world'], 'hel')
    assert type(r).__name__ == 'list'
    assert r == ['hello', 'help']


def test_c6_r1():
    # [R1/normal] Substring no meio da string
    r = filter_by_substring(['xaxbx', 'xyz', 'bab'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['bab']


def test_c7_r1():
    # [R1/normal] Substring no final da string
    r = filter_by_substring(['testa', 'testb', 'ab'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['testa', 'ab']


def test_c8_r1():
    # [R1/normal] Substring no início da string
    r = filter_by_substring(['ab', 'ba', 'cab'], 'ab')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cab']


def test_c9_r1():
    # [R1/normal] Diferenciação de maiúsculas e minúsculas
    r = filter_by_substring(['Abc', 'abc', 'ABC'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c10_r1():
    # [R1/normal] Preserva a ordem original dos elementos filtrados
    r = filter_by_substring(['zza', 'b', 'aza', 'c', 'a'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['zza', 'aza', 'a']


def test_c11_r1():
    # [R1/normal] Lista com um único elemento que contém a substring
    r = filter_by_substring(['banana'], 'nan')
    assert type(r).__name__ == 'list'
    assert r == ['banana']


def test_c12_r1():
    # [R1/normal] Lista com um único elemento que não contém a substring
    r = filter_by_substring(['banana'], 'x')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/normal] Strings duplicadas são retornadas duplicadas
    r = filter_by_substring(['ab', 'ab', 'cd'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab']


def test_c14_r1():
    # [R1/fronteira] Substring vazia: toda string contém a substring vazia
    r = filter_by_substring(['abc', '', 'x'], '')
    assert type(r).__name__ == 'list'
    assert r == ['abc', '', 'x']


def test_c15_r1():
    # [R1/fronteira] String vazia dentro da lista não contém substring não vazia
    r = filter_by_substring(['', 'a', 'ba'], 'a')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'ba']


def test_c16_r1():
    # [R1/fronteira] Substring igual à string inteira
    r = filter_by_substring(['abc', 'abcd', 'ab'], 'abc')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'abcd']


def test_c17_r1():
    # [R1/fronteira] Substring maior que algumas strings da lista
    r = filter_by_substring(['ab', 'abcdef', 'xabcx'], 'abcd')
    assert type(r).__name__ == 'list'
    assert r == ['abcdef']


def test_c18_r1():
    # [R1/fronteira] Lista com uma única string vazia e substring vazia
    r = filter_by_substring([''], '')
    assert type(r).__name__ == 'list'
    assert r == ['']


def test_c19_r1():
    # [R1/normal] Caracteres especiais e espaços na substring
    r = filter_by_substring(['a b', 'ab', 'a-b'], ' ')
    assert type(r).__name__ == 'list'
    assert r == ['a b']


def test_c20_r1():
    # [R1/normal] Substring com caracteres acentuados
    r = filter_by_substring(['café', 'cafe', 'chá'], 'é')
    assert type(r).__name__ == 'list'
    assert r == ['café']


def test_c21_r1():
    # [R1/normal] Substring numérica dentro de strings
    r = filter_by_substring(['a1', '12', 'b3', '21'], '2')
    assert type(r).__name__ == 'list'
    assert r == ['12', '21']


def test_c22_r1():
    # [R1/invalida] Lista de entrada vazia com substring não vazia (entrada válida de borda)
    r = filter_by_substring([], 'xyz')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c23_r1():
    # [R1/normal] Passagem da substring via keyword argument
    r = filter_by_substring(strings=['abc', 'xyz', 'cab'], substring='ab')
    assert type(r).__name__ == 'list'
    assert r == ['abc', 'cab']
