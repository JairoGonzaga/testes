"""Testes gerados pela condição B2 (agente v2) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna None
    assert longest([]) == None


def test_c2_r1():
    # [R1/normal] Lista com um único elemento retorna esse elemento
    assert longest(['a']) == 'a'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: strings de tamanhos 1, 1, 1 retornam a primeira
    assert longest(['a', 'b', 'c']) == 'a'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: tamanhos crescentes retornam a mais longa
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_c5_r1():
    # [R1/normal] Mais longa está no início, não precisa ser a última
    assert longest(['abcd', 'ab', 'a']) == 'abcd'


def test_c6_r1():
    # [R1/normal] Mais longa está no meio da lista
    assert longest(['a', 'abc', 'ab']) == 'abc'


def test_c7_r1():
    # [R1/normal] Empate entre duas strings de mesmo comprimento: retorna a primeira
    assert longest(['ab', 'cd']) == 'ab'


def test_c8_r1():
    # [R1/normal] Empate na maior tamanho: retorna a primeira das mais longas
    assert longest(['a', 'xyz', 'bb', 'uvw']) == 'xyz'


def test_c9_r1():
    # [R1/normal] Empate no início e no fim com mais longa no meio: retorna a primeira ocorrência da maior
    assert longest(['ab', 'abcd', 'xy', 'abcd']) == 'abcd'


def test_c10_r1():
    # [R1/fronteira] Strings vazias misturadas: a vazia não é a mais longa
    assert longest(['', 'a', '']) == 'a'


def test_c11_r1():
    # [R1/fronteira] Todas as strings vazias: retorna a primeira (string vazia), não None
    assert longest(['', '', '']) == ''


def test_c12_r1():
    # [R1/fronteira] String vazia única retorna a string vazia, não None
    assert longest(['']) == ''


def test_c13_r1():
    # [R1/normal] Strings de tamanhos decrescentes: retorna a primeira (a mais longa)
    assert longest(['abc', 'ab', 'a']) == 'abc'


def test_c14_r1():
    # [R1/normal] Diferença de um caractere decide a maior
    assert longest(['abcde', 'abcdef', 'abcd']) == 'abcdef'


def test_c15_r1():
    # [R1/normal] Strings com espaços e caracteres especiais contam pelo comprimento
    assert longest(['a b', 'ab', 'a  b c']) == 'a  b c'


def test_c16_r1():
    # [R1/normal] Duplicatas da string mais longa: retorna a primeira ocorrência
    assert longest(['xx', 'yyy', 'yyy', 'z']) == 'yyy'


def test_c17_r1():
    # [R1/normal] Comprimento de dois caracteres vence strings de um caractere
    assert longest(['z', 'y', 'xx', 'w']) == 'xx'


def test_c18_r1():
    # [R1/normal] Strings com caracteres unicode: contam por número de caracteres
    assert longest(['ação', 'é', 'olá']) == 'ação'


def test_c19_r1():
    # [R1/normal] Lista longa com a mais longa no final
    assert longest(['a', 'bb', 'c', 'dd', 'e', 'ffff']) == 'ffff'


def test_c20_r1():
    # [R1/normal] Duas strings, a segunda mais longa
    assert longest(['curta', 'muito mais longa']) == 'muito mais longa'


def test_c21_r1():
    # [R1/normal] Duas strings, a primeira mais longa
    assert longest(['muito mais longa', 'curta']) == 'muito mais longa'


def test_c22_r1():
    # [R1/normal] Strings de comprimento igual com conteúdo diferente: retorna a primeira
    assert longest(['zzz', 'aaa', 'mmm']) == 'zzz'
