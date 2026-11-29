"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef112_reverse_delete."""

import math

import pytest

from alvo import reverse_delete


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'e' de 'abcde', resultado 'bcd' não é palíndromo
    r = reverse_delete('abcde', 'ae')
    assert type(r).__name__ == 'tuple'
    assert r == ('bcd', False)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: remove 'b' de 'abcdef', resultado 'acdef' não é palíndromo
    r = reverse_delete('abcdef', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('acdef', False)


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'b' de 'abcdedcba', resultado 'cdedc' é palíndromo
    r = reverse_delete('abcdedcba', 'ab')
    assert type(r).__name__ == 'tuple'
    assert r == ('cdedc', True)


def test_c4_r1():
    # [R1/normal] Nenhum caractere de s está em c: string deve permanecer inalterada
    r = reverse_delete('xyz', 'ab')
    assert type(r).__name__ == 'tuple'
    assert r == ('xyz', False)


def test_c5_r1():
    # [R1/normal] Todos os caracteres de s são removidos, resultado vazio
    r = reverse_delete('aaa', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c6_r1():
    # [R1/normal] Remoção resulta em um único caractere, que é palíndromo
    r = reverse_delete('abc', 'ab')
    assert type(r).__name__ == 'tuple'
    assert r == ('c', True)


def test_c7_r1():
    # [R1/normal] Remoção resulta em palíndromo de comprimento par
    r = reverse_delete('abba', '')
    assert type(r).__name__ == 'tuple'
    assert r == ('abba', True)


def test_c8_r1():
    # [R1/normal] Palíndromo de comprimento ímpar sem remoção
    r = reverse_delete('aba', 'z')
    assert type(r).__name__ == 'tuple'
    assert r == ('aba', True)


def test_c9_r1():
    # [R1/normal] Diferenciação de maiúsculas: 'A' não remove 'a', resultado não palíndromo
    r = reverse_delete('aAb', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('Ab', False)


def test_c10_r1():
    # [R1/normal] Caractere repetido em c não altera a remoção
    r = reverse_delete('abcabc', 'aa')
    assert type(r).__name__ == 'tuple'
    assert r == ('bcbc', False)


def test_c11_r1():
    # [R1/normal] Caracteres não alfabéticos (espaço e dígito) tratados como caracteres comuns
    r = reverse_delete('a1 1a', ' ')
    assert type(r).__name__ == 'tuple'
    assert r == ('a11a', True)


def test_c12_r1():
    # [R1/fronteira] s vazia com c não vazia: resultado vazio, que é palíndromo
    r = reverse_delete('', 'abc')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c13_r1():
    # [R1/fronteira] c vazia: nenhuma remoção, string original é avaliada
    r = reverse_delete('abcba', '')
    assert type(r).__name__ == 'tuple'
    assert r == ('abcba', True)


def test_c14_r1():
    # [R1/fronteira] s e c vazias: resultado vazio e palíndromo
    r = reverse_delete('', '')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c15_r1():
    # [R1/fronteira] s de um único caractere presente em c: resultado vazio
    r = reverse_delete('a', 'a')
    assert type(r).__name__ == 'tuple'
    assert r == ('', True)


def test_c16_r1():
    # [R1/fronteira] s de um único caractere ausente em c: resultado é o próprio caractere
    r = reverse_delete('a', 'b')
    assert type(r).__name__ == 'tuple'
    assert r == ('a', True)


def test_c17_r1():
    # [R1/fronteira] Remoção deixa exatamente dois caracteres iguais (palíndromo mínimo par)
    r = reverse_delete('aXXb', 'ab')
    assert type(r).__name__ == 'tuple'
    assert r == ('XX', True)


def test_c18_r1():
    # [R1/fronteira] Remoção deixa dois caracteres diferentes (não palíndromo mínimo)
    r = reverse_delete('abc', 'c')
    assert type(r).__name__ == 'tuple'
    assert r == ('ab', False)


def test_c19_r1():
    # [R1/fronteira] Remoção de caracteres no início e no fim preserva palíndromo do miolo
    r = reverse_delete('xaby ayx', 'xy ')
    assert type(r).__name__ == 'tuple'
    assert r == ('aba', True)


def test_c20_r1():
    # [R1/normal] Palíndromo com caracteres removidos intercalados no meio
    r = reverse_delete('abzcba', 'z')
    assert type(r).__name__ == 'tuple'
    assert r == ('abcba', True)
