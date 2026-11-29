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
    # [R1/fronteira] Nenhum caractere de s pertence a c: resultado é a própria string s, verificando se ela é palíndromo
    assert reverse_delete('abc', 'xyz') == ['abc', False]


def test_c5_r1():
    # [R1/fronteira] Todos os caracteres de s são removidos: resultado é string vazia, que é palíndromo
    assert reverse_delete('abc', 'abc') == ['', True]


def test_c6_r1():
    # [R1/fronteira] String s vazia: resultado vazio, que é palíndromo
    assert reverse_delete('', 'abc') == ['', True]


def test_c7_r1():
    # [R1/fronteira] c vazia: nenhum caractere é removido, e s='aba' é palíndromo
    assert reverse_delete('aba', '') == ['aba', True]


def test_c8_r1():
    # [R1/fronteira] Caractere único em s, sem remoção: palíndromo trivial
    assert reverse_delete('a', 'b') == ['a', True]


def test_c9_r1():
    # [R1/fronteira] Caractere único em s removido por c: resultado vazio, palíndromo
    assert reverse_delete('a', 'a') == ['', True]


def test_c10_r1():
    # [R1/normal] Remoção de todas as ocorrências repetidas de um caractere, mantendo a ordem original
    assert reverse_delete('aabbaa', 'a') == ['bb', True]


def test_c11_r1():
    # [R1/normal] Resultado com comprimento ímpar que é palíndromo
    assert reverse_delete('xaymyx', 'am') == ['xyx', True]


def test_c12_r1():
    # [R1/normal] Resultado com comprimento par que não é palíndromo
    assert reverse_delete('abcd', 'x') == ['abcd', False]


def test_c13_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas: 'A' não é removido por 'a', resultado 'AbA' é palíndromo
    assert reverse_delete('AbAa', 'a') == ['AbA', True]
