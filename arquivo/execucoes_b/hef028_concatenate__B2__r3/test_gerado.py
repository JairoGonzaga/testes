"""Testes gerados pela condição B2 (agente v2) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/normal] Lista vazia deve resultar em string vazia (exemplo da docstring)
    assert concatenate([]) == ''


def test_c2_r1():
    # [R1/normal] Concatenação de três caracteres simples (exemplo da docstring)
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_c3_r1():
    # [R1/normal] Lista com um único elemento devolve esse próprio elemento
    assert concatenate(['xyz']) == 'xyz'


def test_c4_r1():
    # [R1/normal] Concatenação de palavras multi-caractere preserva a ordem
    assert concatenate(['hello', 'world']) == 'helloworld'


def test_c5_r1():
    # [R1/normal] A ordem dos elementos na lista determina a ordem na saída
    assert concatenate(['c', 'b', 'a']) == 'cba'


def test_c6_r1():
    # [R1/normal] Strings com espaços são concatenadas sem alterar os espaços
    assert concatenate(['a ', ' b', 'c']) == 'a  bc'


def test_c7_r1():
    # [R1/normal] Strings com dígitos e símbolos são concatenadas literalmente
    assert concatenate(['1', '+', '2', '=3']) == '1+2=3'


def test_c8_r1():
    # [R1/normal] Caracteres acentuados e Unicode são preservados
    assert concatenate(['ção', 'é', 'ñ']) == 'çãoéñ'


def test_c9_r1():
    # [R1/normal] Elementos vazios intercalados não alteram o resultado da concatenação
    assert concatenate(['a', '', 'b', '', 'c']) == 'abc'


def test_c10_r1():
    # [R1/fronteira] Lista contendo apenas strings vazias resulta em string vazia
    assert concatenate(['', '', '']) == ''


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento vazio resulta em string vazia
    assert concatenate(['']) == ''


def test_c12_r1():
    # [R1/fronteira] Primeiro elemento vazio: o restante é concatenado normalmente
    assert concatenate(['', 'x', 'y']) == 'xy'


def test_c13_r1():
    # [R1/fronteira] Último elemento vazio: o restante é concatenado normalmente
    assert concatenate(['x', 'y', '']) == 'xy'


def test_c14_r1():
    # [R1/normal] Elementos repetidos são todos incluídos na saída
    assert concatenate(['ab', 'ab', 'ab']) == 'ababab'


def test_c15_r1():
    # [R1/normal] Lista com muitos elementos de um caractere produz a string esperada
    assert concatenate(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']) == 'abcdefghij'


def test_c16_r1():
    # [R1/normal] Strings de tamanhos diferentes são concatenadas integralmente
    assert concatenate(['a', 'bb', 'ccc', 'dddd']) == 'abbcccdddd'


def test_c17_r1():
    # [R1/normal] Caracteres de controle como quebra de linha são preservados
    assert concatenate(['linha1', '\n', 'linha2']) == 'linha1\nlinha2'


def test_c18_r1():
    # [R1/normal] Lista de string única com espaços é devolvida sem alteração
    assert concatenate(['   ']) == '   '


def test_c19_r1():
    # [R1/normal] Concatenação de strings iguais de um caractere forma repetição do caractere
    assert concatenate(['z', 'z', 'z', 'z']) == 'zzzz'


def test_c20_r1():
    # [R1/normal] Combinação de strings vazias e não vazias de tamanhos variados
    assert concatenate(['', 'ab', '', 'cde', '']) == 'abcde'
