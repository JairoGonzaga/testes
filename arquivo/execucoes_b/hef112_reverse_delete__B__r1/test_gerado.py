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
    # [R1/normal] Quando todos os caracteres de s são removidos, o resultado é string vazia, que é palíndromo
    assert reverse_delete('abc', 'abc') == ['', True]


def test_c5_r1():
    # [R1/normal] Quando c não contém nenhum caractere de s, s permanece inalterada; 'abc' não é palíndromo
    assert reverse_delete('abc', 'xyz') == ['abc', False]


def test_c6_r1():
    # [R1/normal] Quando c não contém nenhum caractere de s, s permanece inalterada; 'aba' é palíndromo
    assert reverse_delete('aba', 'xyz') == ['aba', True]


def test_c7_r1():
    # [R1/fronteira] s vazia com c não vazia: resultado é string vazia, que é palíndromo
    assert reverse_delete('', 'abc') == ['', True]


def test_c8_r1():
    # [R1/fronteira] c vazia: nenhum caractere é removido e s é retornada inalterada
    assert reverse_delete('abcba', '') == ['abcba', True]


def test_c9_r1():
    # [R1/fronteira] s e c vazias: resultado é string vazia e palíndromo
    assert reverse_delete('', '') == ['', True]


def test_c10_r1():
    # [R1/fronteira] s com um único caractere que não está em c: palíndromo trivial
    assert reverse_delete('a', 'b') == ['a', True]


def test_c11_r1():
    # [R1/fronteira] s com um único caractere que está em c: resultado vazio, palíndromo
    assert reverse_delete('a', 'a') == ['', True]


def test_c12_r1():
    # [R1/normal] Remoção de todas as ocorrências repetidas de um caractere de c em s
    assert reverse_delete('aaabaaa', 'a') == ['b', True]


def test_c13_r1():
    # [R1/normal] Verifica que a checagem de palíndromo é feita sobre o resultado já filtrado, não sobre s original: s='abba' não é palíndromo após remover 'a' ('bb' é palíndromo) — resultado 'bb' é palíndromo
    assert reverse_delete('abba', 'a') == ['bb', True]


def test_c14_r1():
    # [R1/normal] Resultado com comprimento par que é palíndromo
    assert reverse_delete('xaayaax', 'xy') == ['aaaa', True]


def test_c15_r1():
    # [R1/normal] Resultado com comprimento par que não é palíndromo
    assert reverse_delete('abcdab', 'cd') == ['abab', True]


def test_c16_r1():
    # [R1/normal] Distinção entre maiúsculas e minúsculas: 'A' não é removido por 'a'; resultado 'AbA' é palíndromo
    assert reverse_delete('AbAa', 'a') == ['AbA', True]
