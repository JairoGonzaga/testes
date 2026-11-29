"""Testes gerados pela condição B (agente) para hef112_reverse_delete."""

import math

import pytest

from alvo import reverse_delete


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'e' de 'abcde' resultando em 'bcd', que não é palíndromo
    assert reverse_delete('abcde', 'ae') == ['bcd', False]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: remove 'b' de 'abcdef' resultando em 'acdef', que não é palíndromo
    assert reverse_delete('abcdef', 'b') == ['acdef', False]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'b' de 'abcdedcba' resultando em 'cdedc', que é palíndromo
    assert reverse_delete('abcdedcba', 'ab') == ['cdedc', True]


def test_c4_r1():
    # [R1/fronteira] String s vazia resulta em string vazia, que é palíndromo
    assert reverse_delete('', 'abc') == ['', True]


def test_c5_r1():
    # [R1/fronteira] String c vazia não remove nenhum caractere; 'aba' é palíndromo
    assert reverse_delete('aba', '') == ['aba', True]


def test_c6_r1():
    # [R1/fronteira] Todos os caracteres de s são removidos, resultando em string vazia, que é palíndromo
    assert reverse_delete('abc', 'abc') == ['', True]


def test_c7_r1():
    # [R1/fronteira] Um único caractere é palíndromo
    assert reverse_delete('a', 'b') == ['a', True]


def test_c8_r1():
    # [R1/normal] Nenhum caractere de c está em s; s permanece inalterada e não é palíndromo
    assert reverse_delete('xyz', 'abc') == ['xyz', False]


def test_c9_r1():
    # [R1/normal] Remoção de todas as ocorrências repetidas de um caractere: 'aaaa' com c='a' resulta em vazio, que é palíndromo
    assert reverse_delete('aaaa', 'a') == ['', True]


def test_c10_r1():
    # [R1/normal] Resultado palíndromo de comprimento par
    assert reverse_delete('abba', 'x') == ['abba', True]
