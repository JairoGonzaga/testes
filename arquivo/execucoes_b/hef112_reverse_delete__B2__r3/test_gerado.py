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
    # [R1/normal] Remover todos os caracteres de s resulta em string vazia, que é palíndromo
    assert reverse_delete('abc', 'abc') == ('', True)


def test_c5_r1():
    # [R1/normal] Nenhum caractere de s está em c: string resultante é igual a s e é palíndromo
    assert reverse_delete('abba', 'xyz') == ('abba', True)


def test_c6_r1():
    # [R1/normal] Nenhum caractere de s está em c e s não é palíndromo
    assert reverse_delete('abc', 'xyz') == ('abc', False)


def test_c7_r1():
    # [R1/normal] c vazio: nenhum caractere é removido, resultado igual a s
    assert reverse_delete('racecar', '') == ('racecar', True)


def test_c8_r1():
    # [R1/fronteira] s vazio: resultado é string vazia, que é palíndromo
    assert reverse_delete('', 'abc') == ('', True)


def test_c9_r1():
    # [R1/fronteira] s e c vazios: resultado vazio e palíndromo
    assert reverse_delete('', '') == ('', True)


def test_c10_r1():
    # [R1/fronteira] s com um único caractere que não está em c: resultado é o próprio caractere, palíndromo
    assert reverse_delete('a', 'b') == ('a', True)


def test_c11_r1():
    # [R1/fronteira] s com um único caractere que está em c: resultado vazio, palíndromo
    assert reverse_delete('a', 'a') == ('', True)


def test_c12_r1():
    # [R1/normal] Remoção de todas as ocorrências de um caractere repetido
    assert reverse_delete('aaaa', 'a') == ('', True)


def test_c13_r1():
    # [R1/normal] Remoção de caractere central preservando palíndromo restante
    assert reverse_delete('abcba', 'c') == ('abba', True)


def test_c14_r1():
    # [R1/normal] Remoção de caractere que deixa palíndromo ímpar
    assert reverse_delete('abxcba', 'x') == ('abcba', True)


def test_c15_r1():
    # [R1/normal] Remoção resulta em string não palíndroma de dois caracteres
    assert reverse_delete('ab', 'z') == ('ab', False)


def test_c16_r1():
    # [R1/normal] Remoção resulta em dois caracteres iguais: palíndromo
    assert reverse_delete('aab', 'b') == ('aa', True)


def test_c17_r1():
    # [R1/normal] Comparação sensível a maiúsculas: 'A' não é removido por 'a'
    assert reverse_delete('Aa', 'a') == ('A', True)


def test_c18_r1():
    # [R1/normal] Caracteres de c que não aparecem em s não alteram o resultado
    assert reverse_delete('hello', 'xyzq') == ('hello', False)


def test_c19_r1():
    # [R1/normal] Remoção de caracteres numéricos resulta em palíndromo
    assert reverse_delete('1221x', 'x') == ('1221', True)


def test_c20_r1():
    # [R1/normal] Remoção de espaço em string com espaços
    assert reverse_delete('a b a', ' ') == ('aba', True)


def test_c21_r1():
    # [R1/invalida] Entrada s não é string (inteiro): comportamento de erro esperado
    with pytest.raises(TypeError):
        reverse_delete(123, 'a')


def test_c22_r1():
    # [R1/invalida] Entrada c não é string (None): comportamento de erro esperado
    with pytest.raises(TypeError):
        reverse_delete('abc', None)
