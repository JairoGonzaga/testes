"""Testes gerados pela condição B2 (agente v2) para hef007_filter_by_substring."""

import math

import pytest

from alvo import filter_by_substring


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia (exemplo da docstring)
    assert filter_by_substring([], 'a') == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: mantém apenas strings que contêm 'a', na ordem original
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém o substring: retorna lista vazia
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm o substring: retorna todas, na mesma ordem
    assert filter_by_substring(['xa', 'ax', 'bab'], 'a') == ['xa', 'ax', 'bab']


def test_c5_r1():
    # [R1/normal] Preserva a ordem original dos elementos filtrados
    assert filter_by_substring(['cat', 'dog', 'cab', 'bat', 'ant'], 'a') == ['cat', 'cab', 'bat', 'ant']


def test_c6_r1():
    # [R1/normal] Preserva duplicatas presentes na lista de entrada
    assert filter_by_substring(['abc', 'xyz', 'abc', 'xyz'], 'b') == ['abc', 'abc']


def test_c7_r1():
    # [R1/normal] Substring coincidente com a string inteira é aceito
    assert filter_by_substring(['abc', 'def'], 'abc') == ['abc']


def test_c8_r1():
    # [R1/normal] Substring encontrado no meio da string
    assert filter_by_substring(['xxhelloxx', 'world'], 'ell') == ['xxhelloxx']


def test_c9_r1():
    # [R1/normal] Substring encontrado no início da string
    assert filter_by_substring(['hello', 'ahello', 'xyz'], 'hel') == ['hello']


def test_c10_r1():
    # [R1/normal] Substring encontrado no fim da string
    assert filter_by_substring(['hello', 'helloa', 'xyz'], 'lo') == ['hello']


def test_c11_r1():
    # [R1/normal] A comparação diferencia maiúsculas de minúsculas
    assert filter_by_substring(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_c12_r1():
    # [R1/fronteira] String vazia como elemento da lista: não contém um substring não vazio
    assert filter_by_substring(['', 'a', ''], 'a') == ['a']


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento que contém o substring
    assert filter_by_substring(['a'], 'a') == ['a']


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento que não contém o substring
    assert filter_by_substring(['b'], 'a') == []


def test_c15_r1():
    # [R1/fronteira] Substring de um caractere, aparecendo na última posição de uma string
    assert filter_by_substring(['bcd', 'bca'], 'a') == ['bca']


def test_c16_r1():
    # [R1/fronteira] Strings contendo caracteres especiais e espaços são tratadas literalmente
    assert filter_by_substring(['a b', 'a.b', 'ab'], ' ') == ['a b']


def test_c17_r1():
    # [R1/fronteira] Substring vazio está contido em toda string (comportamento de 'contém' em Python)
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c18_r1():
    # [R1/fronteira] Substring vazio com lista vazia retorna lista vazia
    assert filter_by_substring([], '') == []


def test_c19_r1():
    # [R1/normal] Substring maior que as strings da lista: nenhum elemento é aceito
    assert filter_by_substring(['ab', 'cd'], 'abcdef') == []


def test_c20_r1():
    # [R1/normal] Substring com múltiplos caracteres presente em algumas strings
    assert filter_by_substring(['apple', 'banana', 'pineapple', 'grape'], 'apple') == ['apple', 'pineapple']


def test_c21_r1():
    # [R1/normal] Strings com caracteres unicode são comparadas corretamente
    assert filter_by_substring(['café', 'chá', 'pão'], 'é') == ['café']


def test_c22_r1():
    # [R1/invalida] Substring não-string (inteiro) deve levantar TypeError ao ser buscado em strings
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], 1)
