"""Testes gerados pela condição B2 (agente v2) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Palavra com mais caracteres únicos (string tem 6 únicos) vence as demais
    assert find_max(['name', 'of', 'string']) == 'string'


def test_c2_r1():
    # [R1/normal] Empate entre 'name' e 'enam' (4 únicos cada): retorna a que vem primeiro lexicograficamente, 'enam'
    assert find_max(['name', 'enam', 'game']) == 'enam'


def test_c3_r1():
    # [R1/normal] Palavra com muitos caracteres repetidos ('aaaaaaa', 1 único) não vence palavras com mais únicos
    assert find_max(['aaaaaaa', 'bb', 'cc']) == 'bb'


def test_c4_r1():
    # [R1/normal] Lista com uma única palavra retorna essa palavra
    assert find_max(['hello']) == 'hello'


def test_c5_r1():
    # [R1/normal] Todas as palavras com a mesma quantidade de únicos: retorna a menor lexicograficamente
    assert find_max(['cab', 'bca', 'abc']) == 'abc'


def test_c6_r1():
    # [R1/normal] Empate em número de únicos: a ordem lexicográfica decide, independentemente da posição na lista
    assert find_max(['zyx', 'abc', 'mno']) == 'abc'


def test_c7_r1():
    # [R1/normal] Palavra mais longa com muitos repetidos perde para palavra curta com mais únicos
    assert find_max(['aabbccddeeff', 'abcdef']) == 'abcdef'


def test_c8_r1():
    # [R1/normal] Contagem de caracteres únicos é feita sobre caracteres distintos, não sobre tamanho da string
    assert find_max(['abcabcabc', 'xyzw']) == 'xyzw'


def test_c9_r1():
    # [R1/normal] Comparação lexicográfica entre palavras de prefixo comum: 'ab' vem antes de 'abc' com mesmo número de únicos
    assert find_max(['abc', 'ab']) == 'ab'


def test_c10_r1():
    # [R1/normal] Maior número de únicos em palavra não-primeira da lista
    assert find_max(['a', 'bc', 'def', 'g']) == 'def'


def test_c11_r1():
    # [R1/normal] Maior número de únicos em palavra última da lista
    assert find_max(['a', 'bb', 'ccc', 'abcd']) == 'abcd'


def test_c12_r1():
    # [R1/normal] Distinção entre maiúsculas e minúsculas: 'AB' tem 2 únicos, 'ab' tem 2; empate, 'AB' vem antes lexicograficamente
    assert find_max(['ab', 'AB']) == 'AB'


def test_c13_r1():
    # [R1/normal] Palavra com caracteres únicos maiores vence quando há diferença de 1 único
    assert find_max(['abcd', 'abce', 'abcdf']) == 'abcdf'


def test_c14_r1():
    # [R1/fronteira] Duas palavras com exatamente 1 caractere único cada: retorna a lexicograficamente menor
    assert find_max(['bbb', 'aaa']) == 'aaa'


def test_c15_r1():
    # [R1/fronteira] Palavra de um único caractere com um só caractere único contra palavra de 2 únicos
    assert find_max(['a', 'ab']) == 'ab'


def test_c16_r1():
    # [R1/fronteira] Palavras idênticas na lista: retorna a palavra (empate trivial)
    assert find_max(['same', 'same']) == 'same'


def test_c17_r1():
    # [R1/fronteira] Palavra com todos os caracteres do alfabeto de 26 letras vence palavra de 25 únicos
    assert find_max(['abcdefghijklmnopqrstuvwxyz', 'abcdefghijklmnopqrstuvwxy']) == 'abcdefghijklmnopqrstuvwxyz'


def test_c18_r1():
    # [R1/fronteira] Palavra vazia tem 0 caracteres únicos e perde para qualquer palavra não vazia
    assert find_max(['', 'a']) == 'a'


def test_c19_r1():
    # [R1/fronteira] Lista contendo apenas uma palavra vazia retorna a string vazia
    assert find_max(['']) == ''


def test_c20_r1():
    # [R1/fronteira] Empate entre palavra mais curta e mais longa com mesmo número de únicos: vence a lexicograficamente menor
    assert find_max(['xyz', 'xy']) == 'xy'


def test_c21_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e símbolos) contam como caracteres únicos
    assert find_max(['a1!', 'ab']) == 'a1!'


def test_c22_r1():
    # [R1/normal] Vários empates com mesmo número de únicos: retorna a lexicograficamente menor entre todos
    assert find_max(['dcb', 'abc', 'cab', 'zyx']) == 'abc'


def test_c23_r1():
    # [R1/invalida] Lista vazia não possui palavra para retornar; a função deve sinalizar erro
    with pytest.raises(ValueError):
        find_max([])
