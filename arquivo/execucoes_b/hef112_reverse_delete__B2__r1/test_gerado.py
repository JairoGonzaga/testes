"""Testes gerados pela condição B2 (agente v2) para hef112_reverse_delete."""

import math

import pytest

from alvo import reverse_delete


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'e' de 'abcde' e resultado 'bcd' não é palíndromo
    assert reverse_delete('abcde', 'ae') == ('bcd', False)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: remove 'b' de 'abcdef' e resultado 'acdef' não é palíndromo
    assert reverse_delete('abcdef', 'b') == ('acdef', False)


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'b' de 'abcdedcba' e resultado 'cdedc' é palíndromo
    assert reverse_delete('abcdedcba', 'ab') == ('cdedc', True)


def test_c4_r1():
    # [R1/normal] Nenhum caractere de s está em c: resultado é a própria string original
    assert reverse_delete('abc', 'xyz') == ('abc', False)


def test_c5_r1():
    # [R1/normal] Todos os caracteres de s estão em c: resultado é string vazia, que é palíndromo
    assert reverse_delete('abc', 'abc') == ('', True)


def test_c6_r1():
    # [R1/normal] Remoção de todas as ocorrências de um caractere repetido
    assert reverse_delete('aaaa', 'a') == ('', True)


def test_c7_r1():
    # [R1/normal] Caractere único que não é removido: resultado é palíndromo trivial
    assert reverse_delete('a', 'b') == ('a', True)


def test_c8_r1():
    # [R1/normal] Caractere único que é removido: resultado vazio é palíndromo
    assert reverse_delete('a', 'a') == ('', True)


def test_c9_r1():
    # [R1/normal] Remoção de caractere central produz palíndromo
    assert reverse_delete('abcba', 'c') == ('abba', True)


def test_c10_r1():
    # [R1/normal] Resultado com comprimento ímpar que é palíndromo
    assert reverse_delete('xaxyx', 'a') == ('xxyx', False)


def test_c11_r1():
    # [R1/normal] Resultado de comprimento ímpar palíndromo após remoção
    assert reverse_delete('abzbaq', 'q') == ('abzba', True)


def test_c12_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas: 'A' não remove 'a'
    assert reverse_delete('aAa', 'A') == ('aa', True)


def test_c13_r1():
    # [R1/normal] Caracteres especiais e espaços tratados como caracteres comuns
    assert reverse_delete('a b a', ' ') == ('aaa', True)


def test_c14_r1():
    # [R1/normal] Remoção de caracteres que tornam o resultado não palíndromo
    assert reverse_delete('racecar', 'r') == ('aceca', True)


def test_c15_r1():
    # [R1/normal] Resultado não palíndromo com múltiplos caracteres distintos
    assert reverse_delete('hello', 'l') == ('heo', False)


def test_c16_r1():
    # [R1/fronteira] String s vazia: resultado vazio, que é palíndromo
    assert reverse_delete('', 'abc') == ('', True)


def test_c17_r1():
    # [R1/fronteira] String c vazia: nenhum caractere é removido
    assert reverse_delete('abba', '') == ('abba', True)


def test_c18_r1():
    # [R1/fronteira] Ambas as strings vazias: resultado vazio, palíndromo
    assert reverse_delete('', '') == ('', True)


def test_c19_r1():
    # [R1/fronteira] Palíndromo de dois caracteres iguais após remoção
    assert reverse_delete('aab', 'b') == ('aa', True)


def test_c20_r1():
    # [R1/fronteira] Dois caracteres diferentes após remoção não formam palíndromo
    assert reverse_delete('abc', 'c') == ('ab', False)
