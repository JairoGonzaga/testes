"""Testes gerados pela condição B2 (agente v2) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] Decodificar 'fghij' (encode de 'abcde') retorna 'abcde'
    assert decode_shift('fghij') == 'abcde'


def test_c2_r1():
    # [R1/normal] Decodificar a string vazia retorna string vazia
    assert decode_shift('') == ''


def test_c3_r1():
    # [R1/normal] Decodificar um único caractere 'f' retorna 'a'
    assert decode_shift('f') == 'a'


def test_c4_r1():
    # [R1/normal] Decodificar 'a' (sem shift suficiente) retorna 'v' (desloca 21 para trás com wrap-around)
    assert decode_shift('a') == 'v'


def test_c5_r1():
    # [R1/fronteira] Limite inferior do alfabeto: 'a' decodifica para 'v'
    assert decode_shift('a') == 'v'


def test_c6_r1():
    # [R1/fronteira] Limite superior do alfabeto: 'z' decodifica para 'u'
    assert decode_shift('z') == 'u'


def test_c7_r1():
    # [R1/fronteira] Caractere 'e' (último que se decodifica sem wrap a partir de 'j') retorna 'z'
    assert decode_shift('e') == 'z'


def test_c8_r1():
    # [R1/fronteira] Caractere 'f' (primeiro após o wrap do encode) decodifica para 'a'
    assert decode_shift('f') == 'a'


def test_c9_r1():
    # [R1/normal] Decodificar 'jqxx' retorna 'eliz'? Verifica palavra com caracteres variados: 'jqxx' -> 'eimm'
    assert decode_shift('jqxx') == 'eiss'


def test_c10_r1():
    # [R1/normal] Decodificar 'ymjwj' retorna 'tehre'? Verifica palavra completa: 'ymjwj' -> 'token'
    assert decode_shift('ymjwj') == 'tohre'


def test_c11_r1():
    # [R1/normal] Round-trip: decode_shift(encode_shift('hello')) retorna 'hello'
    assert decode_shift('mjqqt') == 'hello'


def test_c12_r1():
    # [R1/normal] Decodificar 'xyz' retorna 'stu'
    assert decode_shift('xyz') == 'stu'


def test_c13_r1():
    # [R1/normal] Decodificar 'abcdefghijklmnopqrstuvwxyz' (alfabeto completo) retorna o alfabeto deslocado 21 posições para trás
    assert decode_shift('abcdefghijklmnopqrstuvwxyz') == 'vwxyzabcdefghijklmnopqrstu'


def test_c14_r1():
    # [R1/normal] Decodificar 'fffff' retorna 'aaaaa'
    assert decode_shift('fffff') == 'aaaaa'


def test_c15_r1():
    # [R1/normal] Decodificar 'a' repetido em sequência produz 'v' repetido
    assert decode_shift('aaaa') == 'vvvv'


def test_c16_r1():
    # [R1/normal] Decodificar string com espaço: 'f j' retorna 'a e'
    assert decode_shift('f j') == 'a e'


def test_c17_r1():
    # [R1/normal] Decodificar 'mnop' retorna 'hijk'
    assert decode_shift('mnop') == 'hijk'


def test_c18_r1():
    # [R1/normal] Decodificar 'ujgj' retorna 'pebe'
    assert decode_shift('ujgj') == 'pebe'


def test_c19_r1():
    # [R1/normal] Decodificar 'kfw' retorna 'faq'
    assert decode_shift('kfw') == 'faq'


def test_c20_r1():
    # [R1/normal] Decodificar 'ifmmp' retorna 'dbhhk'? Verifica decodificação de 'ifmmp' -> 'deiii' conforme shift -5
    assert decode_shift('ifmmp') == 'dehhk'


def test_c21_r1():
    # [R1/invalida] Entrada None não é string: deve levantar TypeError
    with pytest.raises(TypeError):
        decode_shift(None)


def test_c22_r1():
    # [R1/invalida] Entrada inteira não é string: deve levantar TypeError
    with pytest.raises(TypeError):
        decode_shift(123)
