"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/normal] Lista vazia resulta em string vazia
    r = concatenate([])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c2_r1():
    # [R1/normal] Concatenação de três letras simples, exemplo da docstring
    r = concatenate(['a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c3_r1():
    # [R1/normal] Lista com um único elemento retorna o próprio elemento
    r = concatenate(['xyz'])
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c4_r1():
    # [R1/normal] Strings de tamanhos diferentes são concatenadas na ordem da lista
    r = concatenate(['ab', 'c', 'def'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdef'


def test_c5_r1():
    # [R1/normal] Ordem dos elementos deve ser preservada (inversão da lista do C4)
    r = concatenate(['def', 'c', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'defcab'


def test_c6_r1():
    # [R1/normal] Palavras com espaços internos são preservadas sem alteração
    r = concatenate(['hello ', 'world'])
    assert type(r).__name__ == 'str'
    assert r == 'hello world'


def test_c7_r1():
    # [R1/normal] Strings com dígitos e símbolos são concatenadas literalmente
    r = concatenate(['1', '+', '2'])
    assert type(r).__name__ == 'str'
    assert r == '1+2'


def test_c8_r1():
    # [R1/normal] Strings repetidas são concatenadas todas as vezes
    r = concatenate(['ab', 'ab', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'ababab'


def test_c9_r1():
    # [R1/normal] Acentos e caracteres unicode são preservados
    r = concatenate(['é', 'ç', 'ã'])
    assert type(r).__name__ == 'str'
    assert r == 'éçã'


def test_c10_r1():
    # [R1/normal] Strings vazias dentro da lista não alteram o resultado
    r = concatenate(['a', '', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c11_r1():
    # [R1/fronteira] Lista com apenas uma string vazia resulta em string vazia
    r = concatenate([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/fronteira] Lista com várias strings vazias resulta em string vazia
    r = concatenate(['', '', ''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c13_r1():
    # [R1/fronteira] Primeiro elemento vazio, demais preenchidos
    r = concatenate(['', 'x', 'y'])
    assert type(r).__name__ == 'str'
    assert r == 'xy'


def test_c14_r1():
    # [R1/fronteira] Último elemento vazio, demais preenchidos
    r = concatenate(['x', 'y', ''])
    assert type(r).__name__ == 'str'
    assert r == 'xy'


def test_c15_r1():
    # [R1/fronteira] Duas strings de um caractere, menor lista não trivial
    r = concatenate(['a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c16_r1():
    # [R1/fronteira] Caractere de espaço isolado como elemento
    r = concatenate([' ', ' '])
    assert type(r).__name__ == 'str'
    assert r == '  '


def test_c17_r1():
    # [R1/fronteira] Lista com muitos elementos de um caractere (limite de volume pequeno)
    r = concatenate(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghij'


def test_c18_r1():
    # [R1/fronteira] Newline e tab dentro de elementos são preservados
    r = concatenate(['a\n', '\tb'])
    assert type(r).__name__ == 'str'
    assert r == 'a\n\tb'


def test_c19_r1():
    # [R1/normal] Elementos com maiúsculas e minúsculas são mantidos como estão
    r = concatenate(['Ab', 'cD'])
    assert type(r).__name__ == 'str'
    assert r == 'AbcD'


def test_c20_r1():
    # [R1/normal] Concatenação de palavras comuns em português
    r = concatenate(['bom', 'dia'])
    assert type(r).__name__ == 'str'
    assert r == 'bomdia'
