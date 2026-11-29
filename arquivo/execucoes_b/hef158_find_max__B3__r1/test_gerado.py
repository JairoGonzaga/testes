"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'string' tem mais caracteres únicos que 'name' e 'of'
    r = find_max(['name', 'of', 'string'])
    assert type(r).__name__ == 'str'
    assert r == 'string'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com empate em caracteres únicos: 'enam' e 'game' empatam, vence o lexicograficamente menor
    r = find_max(['name', 'enam', 'game'])
    assert type(r).__name__ == 'str'
    assert r == 'enam'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'aaaaaaa' tem 1 caractere único, mas é o maior entre as palavras
    r = find_max(['aaaaaaa', 'bb', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'aaaaaaa'


def test_c4_r1():
    # [R1/normal] Lista com uma única palavra deve retorná-la
    r = find_max(['abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c5_r1():
    # [R1/normal] Palavra com mais caracteres únicos vence mesmo sendo mais longa em caracteres repetidos
    r = find_max(['aabbcc', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'aabbcc'


def test_c6_r1():
    # [R1/normal] Empate total entre duas palavras de mesmo número de únicos: retorna a menor lexicograficamente, independentemente da ordem na lista
    r = find_max(['zz', 'ab', 'ba'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c7_r1():
    # [R1/normal] Empate com a lexicograficamente menor aparecendo por último na lista
    r = find_max(['xyz', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c8_r1():
    # [R1/normal] Palavras todas com a mesma quantidade de únicos e letras distintas: menor lexicográfica
    r = find_max(['bcd', 'abc', 'cde'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c9_r1():
    # [R1/normal] Caracteres únicos são contados sem repetição: 'abab' tem 2 únicos, 'abc' tem 3 e vence
    r = find_max(['abab', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c10_r1():
    # [R1/normal] Diferenciação entre maiúsculas e minúsculas como caracteres distintos
    r = find_max(['aA', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'aA'


def test_c11_r1():
    # [R1/normal] Palavras com caracteres repetidos dentro e entre palavras; vence a de mais únicos
    r = find_max(['aaa', 'abb', 'abcc'])
    assert type(r).__name__ == 'str'
    assert r == 'abcc'


def test_c12_r1():
    # [R1/normal] Lexicografia: 'ab' vem antes de 'b' apesar de ambas terem 2 únicos
    r = find_max(['b', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c13_r1():
    # [R1/fronteira] Limite inferior: palavras de um único caractere, empate de 1 único, menor lexicográfica
    r = find_max(['c', 'a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c14_r1():
    # [R1/fronteira] Limite: palavra com todos os caracteres idênticos contra palavra com dois únicos
    r = find_max(['zzzz', 'yx'])
    assert type(r).__name__ == 'str'
    assert r == 'yx'


def test_c15_r1():
    # [R1/fronteira] Limite: lista com duas palavras iguais em conteúdo, retorna a palavra
    r = find_max(['same', 'same'])
    assert type(r).__name__ == 'str'
    assert r == 'same'


def test_c16_r1():
    # [R1/fronteira] Limite: palavras com caracteres não alfabéticos (dígitos e símbolos) contados como únicos
    r = find_max(['1122', '123'])
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c17_r1():
    # [R1/fronteira] Limite: palavra vazia tem zero únicos e não deve vencer uma palavra não vazia
    r = find_max(['', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c18_r1():
    # [R1/fronteira] Limite: lista com muitas palavras de mesmo número de únicos, desempate lexicográfico final
    r = find_max(['dd', 'cc', 'bb', 'aa'])
    assert type(r).__name__ == 'str'
    assert r == 'aa'


def test_c19_r1():
    # [R1/invalida] Lista vazia: entrada fora do domínio (a especificação não define o retorno)
    r = find_max([])
    assert type(r).__name__ == 'str'
    assert r == ''
