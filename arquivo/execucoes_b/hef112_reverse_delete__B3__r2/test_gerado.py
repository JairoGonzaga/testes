"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef112_reverse_delete."""

import math

import pytest

from alvo import reverse_delete


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'e' de 'abcde' gerando 'bcd', que não é palíndromo
    r = reverse_delete('abcde', 'ae')
    assert type(r).__name__ == 'tuple'
    assert r == ('bcd', False)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: remove 'b' de 'abcdef' gerando 'acdef', que não é palíndromo
    r = reverse_delete('abcdef', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('acdef', False)


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'b' de 'abcdedcba' gerando 'cdedc', que é palíndromo
    r = reverse_delete('abcdedcba', 'ab')
    assert type(r).__name__ == 'tuple'
    assert r == ('cdedc', True)


def test_c4_r1():
    # [R1/normal] Remoção de todos os caracteres resulta em string vazia, que é palíndromo
    r = reverse_delete('abc', 'abc')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c5_r1():
    # [R1/normal] Nenhum caractere de c aparece em s: string inalterada e não palíndromo
    r = reverse_delete('abc', 'xyz')
    assert type(r).__name__ == 'tuple'
    assert r == ('abc', False)


def test_c6_r1():
    # [R1/normal] Nenhum caractere de c aparece em s, mas s é palíndromo
    r = reverse_delete('aba', 'xyz')
    assert type(r).__name__ == 'tuple'
    assert r == ('aba', True)


def test_c7_r1():
    # [R1/normal] Remoção de um caractere do meio deixa palíndromo ('aba' -> 'aa' ao remover 'b')
    r = reverse_delete('aba', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('aa', True)


def test_c8_r1():
    # [R1/normal] Remoção de um caractere das extremidades deixa string não palíndroma
    r = reverse_delete('abcab', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('bcb', True)


def test_c9_r1():
    # [R1/normal] Um único caractere é sempre palíndromo após remoção
    r = reverse_delete('ab', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('b', True)


def test_c10_r1():
    # [R1/normal] Remoção de todos os caracteres de s quando c tem um único caractere repetido
    r = reverse_delete('aaaa', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c11_r1():
    # [R1/normal] Caracteres de c repetidos em c não alteram o resultado
    r = reverse_delete('abcde', 'aaee')
    assert type(r).__name__ == 'tuple'
    assert r == ('bcd', False)


def test_c12_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas: 'A' não remove 'a'
    r = reverse_delete('aAa', 'A')
    assert type(r).__name__ == 'tuple'
    assert r == ('aa', True)


def test_c13_r1():
    # [R1/normal] Caracteres não alfabéticos (espaço e dígitos) tratados como caracteres comuns
    r = reverse_delete('a1b 1a', '1 ')
    assert type(r).__name__ == 'tuple'
    assert r == ('aba', True)


def test_c14_r1():
    # [R1/fronteira] Limite inferior: s vazia resulta em ('', True)
    r = reverse_delete('', 'abc')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c15_r1():
    # [R1/fronteira] Limite inferior: c vazia não remove nada; 'aba' é palíndromo
    r = reverse_delete('aba', '')
    assert type(r).__name__ == 'tuple'
    assert r == ('aba', True)


def test_c16_r1():
    # [R1/fronteira] Limite inferior: s e c vazias resultam em ('', True)
    r = reverse_delete('', '')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c17_r1():
    # [R1/fronteira] Limite: s de tamanho 1 que é removida resulta em string vazia (palíndromo)
    r = reverse_delete('a', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c18_r1():
    # [R1/fronteira] Limite: s de tamanho 1 que não é removida é palíndromo
    r = reverse_delete('a', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('a', True)


def test_c19_r1():
    # [R1/fronteira] Limite: s de dois caracteres iguais, sem remoção, é palíndromo
    r = reverse_delete('aa', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('aa', True)


def test_c20_r1():
    # [R1/fronteira] Limite: s de dois caracteres diferentes, sem remoção, não é palíndromo
    r = reverse_delete('ab', 'c')
    assert type(r).__name__ == 'tuple'
    assert r == ('ab', False)


def test_c21_r1():
    # [R1/fronteira] Limite: remoção que deixa exatamente dois caracteres iguais ('abba' remove 'b' -> 'aa')
    r = reverse_delete('abba', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('aa', True)
