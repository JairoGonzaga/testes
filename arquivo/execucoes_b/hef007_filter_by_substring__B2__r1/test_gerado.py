"""Testes gerados pela condição B2 (agente v2) para hef007_filter_by_substring."""

import math

import pytest

from alvo import filter_by_substring


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert filter_by_substring([], 'a') == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: filtra strings que contêm 'a'
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string contém a substring, retorna lista vazia
    assert filter_by_substring(['abc', 'bcd', 'cde'], 'z') == []


def test_c4_r1():
    # [R1/normal] Todas as strings contêm a substring, todas são retornadas
    assert filter_by_substring(['abc', 'cab', 'bca'], 'a') == ['abc', 'cab', 'bca']


def test_c5_r1():
    # [R1/normal] Preserva a ordem original das strings na saída
    assert filter_by_substring(['xa', 'b', 'ay', 'c', 'a'], 'a') == ['xa', 'ay', 'a']


def test_c6_r1():
    # [R1/normal] Substring com múltiplos caracteres é verificada como trecho contínuo
    assert filter_by_substring(['hello world', 'help', 'yellow', 'hell'], 'ell') == ['hello world', 'yellow', 'hell']


def test_c7_r1():
    # [R1/normal] Substring que ocorre no meio da string é detectada
    assert filter_by_substring(['abcdef', 'xyz'], 'cd') == ['abcdef']


def test_c8_r1():
    # [R1/normal] Substring que ocorre no início da string é detectada
    assert filter_by_substring(['abcdef', 'xyz'], 'ab') == ['abcdef']


def test_c9_r1():
    # [R1/normal] Substring que ocorre no fim da string é detectada
    assert filter_by_substring(['abcdef', 'xyz'], 'ef') == ['abcdef']


def test_c10_r1():
    # [R1/normal] Distinção entre maiúsculas e minúsculas: 'A' não casa com 'a'
    assert filter_by_substring(['Apple', 'banana', 'APPLE'], 'a') == ['banana']


def test_c11_r1():
    # [R1/normal] Lista com um único elemento que contém a substring
    assert filter_by_substring(['abc'], 'b') == ['abc']


def test_c12_r1():
    # [R1/normal] Lista com um único elemento que não contém a substring
    assert filter_by_substring(['abc'], 'z') == []


def test_c13_r1():
    # [R1/fronteira] Substring vazia: toda string contém a substring vazia
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c14_r1():
    # [R1/fronteira] String vazia na lista não contém substring não vazia
    assert filter_by_substring(['', 'a', 'ba'], 'a') == ['a', 'ba']


def test_c15_r1():
    # [R1/fronteira] Substring maior que a string não é encontrada
    assert filter_by_substring(['ab', 'abc'], 'abcd') == []


def test_c16_r1():
    # [R1/fronteira] Substring igual à string inteira é encontrada
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_c17_r1():
    # [R1/fronteira] Lista vazia com substring vazia retorna lista vazia
    assert filter_by_substring([], '') == []


def test_c18_r1():
    # [R1/normal] Strings com espaços e caracteres especiais são tratadas literalmente
    assert filter_by_substring(['a b', 'a.b', 'ab'], 'a b') == ['a b']


def test_c19_r1():
    # [R1/normal] Substring de um caractere que aparece várias vezes na mesma string
    assert filter_by_substring(['aaa', 'bbb', 'aba'], 'a') == ['aaa', 'aba']


def test_c20_r1():
    # [R1/normal] Strings duplicadas na entrada são retornadas duplicadas na mesma ordem
    assert filter_by_substring(['ab', 'cd', 'ab'], 'a') == ['ab', 'ab']


def test_c21_r1():
    # [R1/normal] Caracteres unicode são tratados como substring literal
    assert filter_by_substring(['café', 'cafe', 'chá'], 'é') == ['café']


def test_c22_r1():
    # [R1/normal] Substring com dígitos e letras em string numérica
    assert filter_by_substring(['a1b2', 'c3', 'd4e5'], '2') == ['a1b2']


def test_c23_r1():
    # [R1/normal] Lista longa com mistura de casamentos e não casamentos
    assert filter_by_substring(['alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta'], 'ta') == ['beta', 'delta']
