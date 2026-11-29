"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica uma string de três caracteres codificada por encode_cyclic (grupo completo)
    r = decode_cyclic('bca')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c2_r1():
    # [R1/normal] Decodifica uma string de seis caracteres formada por dois grupos completos
    r = decode_cyclic('bcaefd')
    assert type(r).__name__ == 'str'
    assert r == 'abcdef'


def test_c3_r1():
    # [R1/normal] Decodifica uma string com um grupo completo seguido de um grupo incompleto de dois caracteres
    r = decode_cyclic('bcaxy')
    assert type(r).__name__ == 'str'
    assert r == 'abcxy'


def test_c4_r1():
    # [R1/normal] Decodifica uma string com grupo completo seguido de um único caractere (grupo incompleto)
    r = decode_cyclic('bcaz')
    assert type(r).__name__ == 'str'
    assert r == 'abcz'


def test_c5_r1():
    # [R1/normal] Decodifica uma string com apenas dígitos numéricos em grupo completo
    r = decode_cyclic('231')
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c6_r1():
    # [R1/normal] Decodifica uma string com caracteres de espaço em grupo completo
    r = decode_cyclic('a b')
    assert type(r).__name__ == 'str'
    assert r == 'ba '


def test_c7_r1():
    # [R1/normal] Decodifica uma string com caracteres especiais em grupo completo
    r = decode_cyclic('!@#')
    assert type(r).__name__ == 'str'
    assert r == '#!@'


def test_c8_r1():
    # [R1/normal] Decodifica uma string com caracteres acentuados em grupo completo
    r = decode_cyclic('ção')
    assert type(r).__name__ == 'str'
    assert r == 'oçã'


def test_c9_r1():
    # [R1/normal] Decodifica uma string longa formada por três grupos completos
    r = decode_cyclic('bcaefdhigkl')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghikl'


def test_c10_r1():
    # [R1/fronteira] Limite inferior: string vazia deve retornar string vazia
    r = decode_cyclic('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c11_r1():
    # [R1/fronteira] Limite: string de um único caractere (grupo incompleto de tamanho 1)
    r = decode_cyclic('a')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c12_r1():
    # [R1/fronteira] Limite: string de dois caracteres (grupo incompleto de tamanho 2)
    r = decode_cyclic('ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c13_r1():
    # [R1/fronteira] Limite: string de três caracteres (primeiro tamanho com grupo completo)
    r = decode_cyclic('abc')
    assert type(r).__name__ == 'str'
    assert r == 'cab'


def test_c14_r1():
    # [R1/fronteira] Limite: string de quatro caracteres (um grupo completo e um incompleto)
    r = decode_cyclic('abcd')
    assert type(r).__name__ == 'str'
    assert r == 'cabd'


def test_c15_r1():
    # [R1/fronteira] Limite: string de cinco caracteres (um grupo completo e um incompleto de tamanho 2)
    r = decode_cyclic('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'cabde'


def test_c16_r1():
    # [R1/fronteira] Limite: string de seis caracteres (dois grupos completos exatos)
    r = decode_cyclic('abcdef')
    assert type(r).__name__ == 'str'
    assert r == 'cabfde'


def test_c17_r1():
    # [R1/fronteira] Limite: string de sete caracteres (dois grupos completos e um incompleto de tamanho 1)
    r = decode_cyclic('abcdefg')
    assert type(r).__name__ == 'str'
    assert r == 'cabfdeg'


def test_c18_r1():
    # [R1/fronteira] Limite: caractere repetido em grupo completo, verifica a rotação quando todos são iguais
    r = decode_cyclic('aaa')
    assert type(r).__name__ == 'str'
    assert r == 'aaa'


def test_c19_r1():
    # [R1/fronteira] Limite: grupo completo com dois caracteres iguais e um diferente
    r = decode_cyclic('aab')
    assert type(r).__name__ == 'str'
    assert r == 'baa'


def test_c22_r1():
    # [R1/normal] Decodifica uma string com caracteres de quebra de linha em grupo completo
    r = decode_cyclic('a\nb')
    assert type(r).__name__ == 'str'
    assert r == 'ba\n'


def test_c23_r1():
    # [R1/normal] Decodifica uma string com letras maiúsculas e minúsculas em grupo completo
    r = decode_cyclic('AbC')
    assert type(r).__name__ == 'str'
    assert r == 'CAb'


def test_c24_r1():
    # [R1/normal] Decodifica uma string com grupo completo de caracteres não-ASCII (emoji)
    r = decode_cyclic('😀ab')
    assert type(r).__name__ == 'str'
    assert r == 'b😀a'
