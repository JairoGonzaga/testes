"""Testes gerados pela condição B2 (agente v2) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica uma string de comprimento 3 codificada por encode_cyclic (rotação à esquerda do grupo)
    assert decode_cyclic('bca') == 'abc'


def test_c2_r1():
    # [R1/normal] Decodifica uma string de comprimento 3 com caracteres distintos
    assert decode_cyclic('ZYX') == 'XZY'


def test_c3_r1():
    # [R1/normal] Decodifica um grupo completo seguido de um grupo parcial de 2 caracteres (que não é rotacionado)
    assert decode_cyclic('bcaef') == 'abcef'


def test_c4_r1():
    # [R1/normal] Decodifica um grupo parcial de 1 caractere isolado, que permanece inalterado
    assert decode_cyclic('a') == 'a'


def test_c5_r1():
    # [R1/normal] Decodifica uma string com dois grupos completos de três caracteres
    assert decode_cyclic('bcaefd') == 'abcdef'


def test_c6_r1():
    # [R1/normal] Decodifica uma string com três grupos completos
    assert decode_cyclic('bcaefdhig') == 'abcdefghi'


def test_c7_r1():
    # [R1/normal] Decodifica uma string com grupos completos e um grupo final de 2 caracteres
    assert decode_cyclic('bcaefdhgi') == 'abcdefhgi'


def test_c8_r1():
    # [R1/normal] Decodifica a string codificada de um texto com espaços
    assert decode_cyclic('ello h') == 'lo he'


def test_c9_r1():
    # [R1/normal] Decodifica caracteres numéricos em um grupo completo
    assert decode_cyclic('231') == '123'


def test_c10_r1():
    # [R1/normal] Decodifica caracteres especiais em um grupo completo
    assert decode_cyclic('!a@') == 'a!@'


def test_c11_r1():
    # [R1/normal] Decodifica caracteres repetidos dentro de um grupo
    assert decode_cyclic('aaa') == 'aaa'


def test_c12_r1():
    # [R1/normal] Decodifica caracteres acentuados/Unicode em um grupo completo
    assert decode_cyclic('ção') == 'não'


def test_c13_r1():
    # [R1/fronteira] String vazia retorna string vazia (nenhum grupo a decodificar)
    assert decode_cyclic('') == ''


def test_c14_r1():
    # [R1/fronteira] Comprimento 2 (abaixo do tamanho de grupo) permanece inalterado
    assert decode_cyclic('ab') == 'ab'


def test_c15_r1():
    # [R1/fronteira] Comprimento 4 é um grupo completo seguido de 1 caractere: só o primeiro grupo é decodificado
    assert decode_cyclic('bcad') == 'abcd'


def test_c16_r1():
    # [R1/fronteira] Comprimento 5 (um grupo completo mais 2 caracteres finais)
    assert decode_cyclic('bcade') == 'abcde'


def test_c17_r1():
    # [R1/fronteira] Comprimento 6 exatamente múltiplo de 3 com dois grupos completos
    assert decode_cyclic('bcaefd') == 'abcdef'


def test_c18_r1():
    # [R1/fronteira] Comprimento 7 com dois grupos completos e um caractere final isolado
    assert decode_cyclic('bcaefdg') == 'abcdefg'


def test_c19_r1():
    # [R1/normal] Ida e volta: decodificar a codificação de 'abcdefg' recupera o original
    assert decode_cyclic('cabdefg') == 'abcdefg'


def test_c20_r1():
    # [R1/normal] Decodifica uma string longa com vários grupos completos e um resto de 1 caractere
    assert decode_cyclic('bcaefdhgiklj m') == 'abcdefghijk lm'


def test_c21_r1():
    # [R1/invalida] Entrada None não é uma string e deve provocar erro de tipo
    with pytest.raises(TypeError):
        decode_cyclic(None)


def test_c22_r1():
    # [R1/invalida] Entrada inteira não é uma string e deve provocar erro de tipo
    with pytest.raises(TypeError):
        decode_cyclic(123)
