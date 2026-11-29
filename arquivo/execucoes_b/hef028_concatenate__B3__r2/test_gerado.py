"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/normal] Lista vazia deve resultar em string vazia
    r = concatenate([])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: três strings de uma letra concatenadas
    r = concatenate(['a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c3_r1():
    # [R1/fronteira] Lista com exatamente um elemento deve retornar esse elemento
    r = concatenate(['x'])
    assert type(r).__name__ == 'str'
    assert r == 'x'


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos, o menor caso com concatenação real
    r = concatenate(['a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c5_r1():
    # [R1/fronteira] Lista contendo apenas string vazia deve resultar em string vazia
    r = concatenate([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c6_r1():
    # [R1/fronteira] Várias strings vazias seguidas devem resultar em string vazia
    r = concatenate(['', '', ''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c7_r1():
    # [R1/fronteira] Strings vazias misturadas com não vazias não devem alterar o conteúdo
    r = concatenate(['', 'a', '', 'b', ''])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c8_r1():
    # [R1/normal] Ordem dos elementos deve ser preservada na concatenação
    r = concatenate(['c', 'a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'cab'


def test_c9_r1():
    # [R1/normal] Strings com múltiplos caracteres devem ser unidas sem separador
    r = concatenate(['ab', 'cd', 'ef'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdef'


def test_c10_r1():
    # [R1/normal] Strings repetidas devem ser concatenadas todas as vezes
    r = concatenate(['a', 'a', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'aaa'


def test_c11_r1():
    # [R1/normal] Espaços dentro das strings devem ser preservados e não ganhar separadores
    r = concatenate(['a ', ' b'])
    assert type(r).__name__ == 'str'
    assert r == 'a  b'


def test_c12_r1():
    # [R1/normal] Caracteres especiais e quebras de linha devem ser preservados
    r = concatenate(['a\n', '\tb'])
    assert type(r).__name__ == 'str'
    assert r == 'a\n\tb'


def test_c13_r1():
    # [R1/normal] Caracteres unicode devem ser concatenados corretamente
    r = concatenate(['é', 'ñ', 'ü'])
    assert type(r).__name__ == 'str'
    assert r == 'éñü'


def test_c14_r1():
    # [R1/normal] Números escritos como texto devem ser concatenados como texto
    r = concatenate(['1', '2', '3'])
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c15_r1():
    # [R1/normal] Uma string longa seguida de uma curta deve ser concatenada na ordem
    r = concatenate(['hello', '!'])
    assert type(r).__name__ == 'str'
    assert r == 'hello!'


def test_c16_r1():
    # [R1/normal] Muitas strings de uma letra formam uma sequência ordenada
    r = concatenate(['a', 'b', 'c', 'd', 'e', 'f', 'g'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdefg'


def test_c17_r1():
    # [R1/normal] Maiúsculas e minúsculas devem ser mantidas sem alteração
    r = concatenate(['A', 'b', 'C'])
    assert type(r).__name__ == 'str'
    assert r == 'AbC'


def test_c18_r1():
    # [R1/normal] Strings com pontuação devem ser concatenadas sem alteração
    r = concatenate(['a,', 'b.', 'c!'])
    assert type(r).__name__ == 'str'
    assert r == 'a,b.c!'


def test_c19_r1():
    # [R1/fronteira] Lista com uma string de um caractere deve retornar a própria string
    r = concatenate(['z'])
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c20_r1():
    # [R1/normal] Concatenação de strings com símbolos e dígitos misturados
    r = concatenate(['a1', '#b', '2$'])
    assert type(r).__name__ == 'str'
    assert r == 'a1#b2$'


def test_c21_r1():
    # [R1/normal] Lista com muitos elementos pequenos deve produzir a concatenação completa
    r = concatenate(['x', 'y', 'z', 'w', 'v', 'u', 't', 's', 'r', 'q'])
    assert type(r).__name__ == 'str'
    assert r == 'xyzwvutsrq'
