"""Testes gerados pela condição B2 (agente v2) para hef112_reverse_delete."""

import math

import pytest

from alvo import reverse_delete


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'e' de 'abcde' resultando em 'bcd', que não é palíndromo
    assert reverse_delete('abcde', 'ae') == ('bcd', False)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: remove 'b' de 'abcdef' resultando em 'acdef', que não é palíndromo
    assert reverse_delete('abcdef', 'b') == ('acdef', False)


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: remove 'a' e 'b' de 'abcdedcba' resultando em 'cdedc', que é palíndromo
    assert reverse_delete('abcdedcba', 'ab') == ('cdedc', True)


def test_c4_r1():
    # [R1/normal] Nenhum caractere de s está em c: string preservada e não palíndromo
    assert reverse_delete('abc', 'xyz') == ('abc', False)


def test_c5_r1():
    # [R1/normal] Nenhum caractere de s está em c e a string original já é palíndromo
    assert reverse_delete('aba', 'xyz') == ('aba', True)


def test_c6_r1():
    # [R1/normal] Todos os caracteres de s são removidos: resultado vazio, que é palíndromo
    assert reverse_delete('abc', 'abc') == ('', True)


def test_c7_r1():
    # [R1/normal] Remoção de todas as ocorrências de um caractere repetido, resultado palíndromo
    assert reverse_delete('aaaxaaa', 'a') == ('x', True)


def test_c8_r1():
    # [R1/normal] Remoção de um único caractere de uma string de tamanho 1 resulta em string vazia palíndromo
    assert reverse_delete('a', 'a') == ('', True)


def test_c9_r1():
    # [R1/normal] String de um único caractere não removido é palíndromo
    assert reverse_delete('a', 'b') == ('a', True)


def test_c10_r1():
    # [R1/normal] Remoção deixa resultado de dois caracteres iguais: palíndromo
    assert reverse_delete('abba', 'b') == ('aa', True)


def test_c11_r1():
    # [R1/normal] Remoção deixa resultado de dois caracteres diferentes: não palíndromo
    assert reverse_delete('abcd', 'cd') == ('ab', False)


def test_c12_r1():
    # [R1/normal] A ordem dos caracteres de c não afeta o resultado
    assert reverse_delete('abcde', 'ea') == ('bcd', False)


def test_c13_r1():
    # [R1/normal] Remoção preserva a ordem dos caracteres restantes
    assert reverse_delete('hello', 'l') == ('heo', False)


def test_c14_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas é respeitada na remoção
    assert reverse_delete('aAbB', 'a') == ('AbB', False)


def test_c15_r1():
    # [R1/normal] Caracteres não alfabéticos (espaços, símbolos) são tratados como caracteres comuns
    assert reverse_delete('a b a', ' ') == ('aba', True)


def test_c16_r1():
    # [R1/fronteira] String s vazia: resultado vazio, que é palíndromo
    assert reverse_delete('', 'abc') == ('', True)


def test_c17_r1():
    # [R1/fronteira] String c vazia: nenhum caractere é removido, verificação de palíndromo sobre s original
    assert reverse_delete('abcba', '') == ('abcba', True)


def test_c18_r1():
    # [R1/fronteira] Ambas as strings vazias: resultado vazio palíndromo
    assert reverse_delete('', '') == ('', True)


def test_c19_r1():
    # [R1/fronteira] Logo abaixo do limite de palíndromo: remoção deixa 'ab' (não palíndromo) em vez de 'aba'
    assert reverse_delete('abab', 'b') == ('aa', True)


def test_c20_r1():
    # [R1/fronteira] Palíndromo de comprimento par com remoção de caractere central de um lado apenas
    assert reverse_delete('abccba', 'c') == ('abba', True)


def test_c21_r1():
    # [R1/fronteira] Resultado de comprimento 2 com caracteres distintos: não palíndromo
    assert reverse_delete('xaby', 'xy') == ('ab', False)


def test_c22_r1():
    # [R1/invalida] Entrada s não-string (inteiro) deve gerar erro de tipo
    with pytest.raises(TypeError):
        reverse_delete(123, 'a')


def test_c23_r1():
    # [R1/invalida] Entrada c não-string (inteiro) deve gerar erro de tipo
    with pytest.raises(TypeError):
        reverse_delete('abc', 1)


def test_c24_r1():
    # [R1/invalida] Entrada s None deve gerar erro de tipo
    with pytest.raises(TypeError):
        reverse_delete(None, 'a')
