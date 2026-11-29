"""Testes gerados pela condição B2 (agente v2) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica string de comprimento múltiplo de 3 codificada com encode_cyclic (ex.: 'abc' -> encode 'bca' -> decode 'abc')
    assert decode_cyclic('bca') == 'abc'


def test_c2_r1():
    # [R1/normal] Decodifica grupo único de 3 caracteres distintos, codificado como 'bca'
    assert decode_cyclic('cab') == 'abc'


def test_c3_r1():
    # [R1/normal] Decodifica string codificada com dois grupos completos de 3 caracteres
    assert decode_cyclic('bcaefd') == 'abcdef'


def test_c4_r1():
    # [R1/normal] Decodifica string com grupos completos seguidos de um grupo parcial de 2 caracteres, que não é rotacionado na codificação
    assert decode_cyclic('bcaefdgh') == 'abcdefgh'


def test_c5_r1():
    # [R1/normal] Decodifica string com grupo parcial de 1 caractere ao final, não alterado pela codificação
    assert decode_cyclic('bcaefdg') == 'abcdefg'


def test_c6_r1():
    # [R1/normal] Decodifica string codificada contendo apenas um grupo parcial de 2 caracteres
    assert decode_cyclic('ab') == 'ab'


def test_c7_r1():
    # [R1/normal] Decodifica string codificada contendo apenas um caractere
    assert decode_cyclic('a') == 'a'


def test_c8_r1():
    # [R1/normal] Decodifica string codificada com caracteres repetidos dentro do grupo
    assert decode_cyclic('aaa') == 'aaa'


def test_c9_r1():
    # [R1/normal] Decodifica string codificada com caracteres numéricos e símbolos
    assert decode_cyclic('2 1 3') == '1 2 3'


def test_c10_r1():
    # [R1/normal] Decodifica string codificada com caracteres acentuados e Unicode
    assert decode_cyclic('éãç') == 'ção'


def test_c11_r1():
    # [R1/normal] Decodifica string codificada com espaços em branco
    assert decode_cyclic('  a') == ' a '


def test_c12_r1():
    # [R1/fronteira] String vazia codificada resulta em string vazia
    assert decode_cyclic('') == ''


def test_c13_r1():
    # [R1/fronteira] Limite: exatamente 3 caracteres (um grupo completo)
    assert decode_cyclic('bca') == 'abc'


def test_c14_r1():
    # [R1/fronteira] Limite: 4 caracteres (um grupo completo mais um caractere parcial)
    assert decode_cyclic('bcad') == 'abcd'


def test_c15_r1():
    # [R1/fronteira] Limite: 5 caracteres (um grupo completo mais dois caracteres parciais)
    assert decode_cyclic('bcade') == 'abcde'


def test_c16_r1():
    # [R1/fronteira] Limite: 6 caracteres (dois grupos completos, sem parcial)
    assert decode_cyclic('bcadef') == 'abcdef'


def test_c17_r1():
    # [R1/normal] Decodifica string codificada longa com múltiplos grupos completos
    assert decode_cyclic('bcadefhigkjlmnoqpr') == 'abcdefghijklmnopqr'


def test_c18_r1():
    # [R1/normal] Decodifica string codificada com grupos completos e grupo parcial de 1 caractere ao final (fronteira de resto)
    assert decode_cyclic('bcadefhigkjlmnoqprs') == 'abcdefghijklmnopqrs'


def test_c19_r1():
    # [R1/normal] Decodifica string codificada com whitespace e quebra de linha
    assert decode_cyclic('bca\nfed') == 'abc\ndef'


def test_c20_r1():
    # [R1/normal] Decodifica string que é inversa exata de encode_cyclic para entrada com múltiplos grupos e resto de 2 caracteres
    assert decode_cyclic('bcaecxyzu') == 'abcdefyz'


def test_c21_r1():
    # [R1/invalida] Entrada não-string (None) deve levantar exceção
    with pytest.raises(TypeError):
        decode_cyclic(None)
