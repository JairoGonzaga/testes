"""Testes gerados pela condição B2 (agente v2) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/normal] Lista vazia deve resultar em string vazia (exemplo da docstring)
    assert concatenate([]) == ''


def test_c2_r1():
    # [R1/normal] Concatenação de três strings de um caractere (exemplo da docstring)
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_c3_r1():
    # [R1/normal] Lista com um único elemento devolve o próprio elemento
    assert concatenate(['abc']) == 'abc'


def test_c4_r1():
    # [R1/normal] Strings de múltiplos caracteres são concatenadas na ordem da lista
    assert concatenate(['foo', 'bar', 'baz']) == 'foobarbaz'


def test_c5_r1():
    # [R1/normal] A ordem dos elementos é preservada (inversão da lista altera o resultado)
    assert concatenate(['c', 'b', 'a']) == 'cba'


def test_c6_r1():
    # [R1/normal] Duas strings concatenadas sem separador
    assert concatenate(['hello', 'world']) == 'helloworld'


def test_c7_r1():
    # [R1/normal] Elementos repetidos são todos incluídos
    assert concatenate(['ab', 'ab', 'ab']) == 'ababab'


def test_c8_r1():
    # [R1/normal] Strings com espaços são concatenadas sem alteração dos espaços
    assert concatenate(['a ', ' b', ' c ']) == 'a  b c '


def test_c9_r1():
    # [R1/normal] Caracteres não ASCII são preservados na concatenação
    assert concatenate(['olá', 'çã', 'é']) == 'oláçãé'


def test_c10_r1():
    # [R1/normal] Caracteres especiais e de controle são preservados
    assert concatenate(['a\n', '\tb', 'c\\']) == 'a\n\tbc\\'


def test_c11_r1():
    # [R1/fronteira] Lista contendo apenas strings vazias resulta em string vazia
    assert concatenate(['', '', '']) == ''


def test_c12_r1():
    # [R1/fronteira] String vazia no início não altera o resultado das demais
    assert concatenate(['', 'a', 'b']) == 'ab'


def test_c13_r1():
    # [R1/fronteira] String vazia no meio não altera o resultado das demais
    assert concatenate(['a', '', 'b']) == 'ab'


def test_c14_r1():
    # [R1/fronteira] String vazia no fim não altera o resultado das demais
    assert concatenate(['a', 'b', '']) == 'ab'


def test_c15_r1():
    # [R1/fronteira] Lista com um único elemento vazio resulta em string vazia
    assert concatenate(['']) == ''


def test_c16_r1():
    # [R1/fronteira] Concatenação de uma string longa com outra de um caractere
    assert concatenate(['x', 'y']) == 'xy'


def test_c17_r1():
    # [R1/normal] Muitas strings pequenas são concatenadas corretamente
    assert concatenate(['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']) == '1234567890'


def test_c18_r1():
    # [R1/normal] Strings numéricas são tratadas como texto e concatenadas
    assert concatenate(['10', '20']) == '1020'


def test_c19_r1():
    # [R1/normal] Lista de várias strings de tamanho médio é concatenada na ordem
    assert concatenate(['alpha', 'beta', 'gamma', 'delta']) == 'alphabetagammadelta'


def test_c20_r1():
    # [R1/normal] Resultado tem comprimento igual à soma dos comprimentos das strings
    assert concatenate(['abc', 'de', 'f']) == 'abcdef'


def test_c21_r1():
    # [R1/invalida] Elemento não-string na lista não é aceito (tipo inválido)
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'b'])


def test_c22_r1():
    # [R1/invalida] Lista com None como elemento não é aceita
    with pytest.raises(TypeError):
        concatenate(['a', None])
