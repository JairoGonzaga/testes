"""Testes gerados pela condição B2 (agente v2) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/fronteira] Lista vazia retorna None (limite inferior do tamanho da lista)
    assert longest([]) == None


def test_c2_r1():
    # [R1/normal] Lista com um único elemento retorna esse elemento
    assert longest(['a']) == 'a'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: todas as strings com mesmo comprimento retorna a primeira
    assert longest(['a', 'b', 'c']) == 'a'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: retorna a string mais longa
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_c5_r1():
    # [R1/normal] String mais longa no início da lista
    assert longest(['abcd', 'ab', 'a']) == 'abcd'


def test_c6_r1():
    # [R1/normal] String mais longa no meio da lista
    assert longest(['a', 'abc', 'ab']) == 'abc'


def test_c7_r1():
    # [R1/normal] String mais longa no final da lista
    assert longest(['a', 'ab', 'abc']) == 'abc'


def test_c8_r1():
    # [R1/normal] Empate entre duas strings de mesmo tamanho máximo: retorna a primeira ocorrência
    assert longest(['xx', 'yy', 'a']) == 'xx'


def test_c9_r1():
    # [R1/normal] Empate no tamanho máximo com a segunda string de mesmo tamanho ao final: retorna a primeira
    assert longest(['a', 'bbb', 'ccc', 'd']) == 'bbb'


def test_c10_r1():
    # [R1/normal] Todas as strings de tamanho diferente em ordem decrescente
    assert longest(['aaaa', 'aaa', 'aa', 'a']) == 'aaaa'


def test_c11_r1():
    # [R1/normal] Todas as strings de tamanho diferente em ordem crescente
    assert longest(['a', 'aa', 'aaa', 'aaaa']) == 'aaaa'


def test_c12_r1():
    # [R1/fronteira] Lista com duas strings de tamanhos distintos (1 e 2), limite de diferença mínima
    assert longest(['a', 'ab']) == 'ab'


def test_c13_r1():
    # [R1/fronteira] Lista com duas strings de mesmo tamanho: retorna a primeira
    assert longest(['ab', 'cd']) == 'ab'


def test_c14_r1():
    # [R1/fronteira] String vazia isolada é retornada (comprimento zero é válido)
    assert longest(['']) == ''


def test_c15_r1():
    # [R1/fronteira] Strings vazias misturadas com uma não vazia: retorna a não vazia
    assert longest(['', '', 'a', '']) == 'a'


def test_c16_r1():
    # [R1/fronteira] Todas as strings vazias: retorna a primeira (empate em comprimento zero)
    assert longest(['', '', '']) == ''


def test_c17_r1():
    # [R1/normal] Strings com espaços: comprimento conta espaços, retorna a mais longa
    assert longest(['a', '  ', ' b ']) == '  '


def test_c18_r1():
    # [R1/normal] Strings com caracteres não ASCII: comprimento em caracteres
    assert longest(['ação', 'é', 'xyz']) == 'ação'


def test_c19_r1():
    # [R1/normal] Strings de mesmo tamanho com conteúdos diferentes, a última é ignorada
    assert longest(['cat', 'dog', 'bird', 'fish']) == 'bird'


def test_c20_r1():
    # [R1/normal] Strings longas com maior comprimento no meio, sem empate
    assert longest(['x', 'yyyyyyyyyy', 'zzzzzzzzzzzz', 'w']) == 'zzzzzzzzzzzz'


def test_c21_r1():
    # [R1/normal] Lista com muitos elementos onde o máximo aparece duas vezes: retorna a primeira ocorrência
    assert longest(['a', 'bb', 'c', 'dd', 'eee', 'ff', 'eee']) == 'eee'


def test_c22_r1():
    # [R1/normal] Duas strings com comprimento máximo iguais repetidas: retorna a primeira ocorrência
    assert longest(['aa', 'bb', 'aa']) == 'aa'
