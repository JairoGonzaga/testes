"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef112_reverse_delete."""

import math

import pytest

from alvo import reverse_delete


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'e' de 'abcde' e resultado não é palíndromo
    r = reverse_delete('abcde', 'ae')
    assert type(r).__name__ == 'tuple'
    assert r == ('bcd', False)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: remove 'b' de 'abcdef', resultado não é palíndromo
    r = reverse_delete('abcdef', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('acdef', False)


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'b' de 'abcdedcba', resultado 'cdedc' é palíndromo
    r = reverse_delete('abcdedcba', 'ab')
    assert type(r).__name__ == 'tuple'
    assert r == ('cdedc', True)


def test_c4_r1():
    # [R1/normal] Remoção de todos os caracteres de s resulta em string vazia (que é palíndromo)
    r = reverse_delete('aaa', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c5_r1():
    # [R1/normal] Nenhum caractere de s está em c: s permanece inalterado
    r = reverse_delete('xyz', 'abc')
    assert type(r).__name__ == 'tuple'
    assert r == ('xyz', False)


def test_c6_r1():
    # [R1/normal] Remoção resulta em palíndromo de tamanho ímpar
    r = reverse_delete('abcba', 'c')
    assert type(r).__name__ == 'tuple'
    assert r == ('abba', True)


def test_c7_r1():
    # [R1/normal] Remoção resulta em palíndromo de tamanho par
    r = reverse_delete('abxxba', 'x')
    assert type(r).__name__ == 'tuple'
    assert r == ('abba', True)


def test_c8_r1():
    # [R1/normal] Remoção resulta em string de um único caractere (palíndromo)
    r = reverse_delete('abc', 'ab')
    assert type(r).__name__ == 'tuple'
    assert r == ('c', True)


def test_c9_r1():
    # [R1/normal] Remoção de caracteres com resultado que não é palíndromo, mas tem simetria parcial
    r = reverse_delete('abcd', 'd')
    assert type(r).__name__ == 'tuple'
    assert r == ('abc', False)


def test_c10_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas: 'A' não remove 'a'
    r = reverse_delete('aAa', 'A')
    assert type(r).__name__ == 'tuple'
    assert r == ('aa', True)


def test_c11_r1():
    # [R1/normal] Caracteres repetidos em c não alteram a remoção
    r = reverse_delete('abcabc', 'aab')
    assert type(r).__name__ == 'tuple'
    assert r == ('cc', True)


def test_c12_r1():
    # [R1/normal] Palíndromo sem remoção: s já é palíndromo e c não tem caracteres de s
    r = reverse_delete('racecar', 'z')
    assert type(r).__name__ == 'tuple'
    assert r == ('racecar', True)


def test_c13_r1():
    # [R1/normal] Remoção de espaço e pontuação preserva os demais caracteres
    r = reverse_delete('a b a', ' ')
    assert type(r).__name__ == 'tuple'
    assert r == ('aba', True)


def test_c14_r1():
    # [R1/fronteira] s vazia: resultado vazio e palíndromo
    r = reverse_delete('', 'abc')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c15_r1():
    # [R1/fronteira] c vazia: nenhuma remoção, s é preservada
    r = reverse_delete('abba', '')
    assert type(r).__name__ == 'tuple'
    assert r == ('abba', True)


def test_c16_r1():
    # [R1/fronteira] s e c vazias: resultado vazio e palíndromo
    r = reverse_delete('', '')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c17_r1():
    # [R1/fronteira] s com um único caractere que está em c: resultado vazio
    r = reverse_delete('a', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c18_r1():
    # [R1/fronteira] s com um único caractere que não está em c: resultado é o próprio caractere
    r = reverse_delete('a', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('a', True)
