"""Testes gerados pela condição B2 (agente v2) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/fronteira] Lista vazia deve retornar None
    assert longest([]) == None


def test_c2_r1():
    # [R1/normal] Lista com um único elemento retorna esse elemento
    assert longest(['a']) == 'a'


def test_c3_r1():
    # [R1/normal] Lista com elementos de mesmo tamanho retorna o primeiro (exemplo da docstring)
    assert longest(['a', 'b', 'c']) == 'a'


def test_c4_r1():
    # [R1/normal] Retorna o mais longo (exemplo da docstring)
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_c5_r1():
    # [R1/normal] O mais longo está no início da lista
    assert longest(['aaaa', 'b', 'cc']) == 'aaaa'


def test_c6_r1():
    # [R1/normal] O mais longo está no meio da lista
    assert longest(['a', 'bbbb', 'cc']) == 'bbbb'


def test_c7_r1():
    # [R1/normal] O mais longo está no fim da lista
    assert longest(['a', 'bb', 'cccc']) == 'cccc'


def test_c8_r1():
    # [R1/fronteira] Empate entre dois strings mais longos: retorna o primeiro
    assert longest(['a', 'xyz', 'bc', 'uvw']) == 'xyz'


def test_c9_r1():
    # [R1/fronteira] Empate no tamanho máximo com o primeiro sendo o de maior índice relativo: retorna o primeiro ocorrido
    assert longest(['zz', 'a', 'yy', 'bbb', 'ccc']) == 'bbb'


def test_c10_r1():
    # [R1/fronteira] Todos os elementos com mesmo tamanho: retorna o primeiro
    assert longest(['xx', 'yy', 'zz']) == 'xx'


def test_c11_r1():
    # [R1/fronteira] String vazia é válida e tem tamanho 0; com lista de apenas vazias retorna a primeira
    assert longest(['', '']) == ''


def test_c12_r1():
    # [R1/fronteira] String vazia não vence string não vazia
    assert longest(['', 'a']) == 'a'


def test_c13_r1():
    # [R1/fronteira] String vazia seguida de não vazia com mesmo comprimento de outra: retorna o primeiro maior
    assert longest(['', '', 'q']) == 'q'


def test_c14_r1():
    # [R1/normal] Strings com espaços contam como caracteres
    assert longest(['a', '  ', 'b']) == '  '


def test_c15_r1():
    # [R1/normal] Strings com caracteres não ASCII
    assert longest(['ação', 'a', 'xy']) == 'ação'


def test_c16_r1():
    # [R1/normal] Strings longas de mesmo tamanho com conteúdos distintos: retorna o primeiro
    assert longest(['abcdefghij', 'klmnopqrst']) == 'abcdefghij'


def test_c17_r1():
    # [R1/normal] Lista com muitos elementos, máximo único no final
    assert longest(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'hhhhhhhh']) == 'hhhhhhhh'


def test_c18_r1():
    # [R1/normal] Dois elementos, o segundo mais longo
    assert longest(['ab', 'abc']) == 'abc'


def test_c19_r1():
    # [R1/normal] Dois elementos, o primeiro mais longo
    assert longest(['abc', 'ab']) == 'abc'


def test_c20_r1():
    # [R1/fronteira] Diferença de um caractere entre candidatos próximos ao máximo
    assert longest(['abcd', 'abcde', 'abcdf']) == 'abcde'


def test_c21_r1():
    # [R1/normal] Lista com strings de tamanhos 1, 2 e 3 em ordem decrescente
    assert longest(['xyz', 'xy', 'x']) == 'xyz'


def test_c22_r1():
    # [R1/normal] Strings com caracteres repetidos e tamanhos diferentes
    assert longest(['aaa', 'aaaa', 'aa']) == 'aaaa'
