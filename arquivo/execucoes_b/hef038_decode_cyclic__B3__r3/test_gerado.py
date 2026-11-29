"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica string de tamanho múltiplo de 3 codificada com encode_cyclic
    r = decode_cyclic('bcaefd')
    assert type(r).__name__ == 'str'
    assert r == 'abcdef'


def test_c2_r1():
    # [R1/normal] Decodifica string com um único grupo completo de 3 caracteres
    r = decode_cyclic('bca')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c3_r1():
    # [R1/normal] Decodifica string codificada com grupo de 3 caracteres numéricos
    r = decode_cyclic('231')
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c4_r1():
    # [R1/normal] Decodifica string com dois grupos completos de 3 caracteres
    r = decode_cyclic('bcadef')
    assert type(r).__name__ == 'str'
    assert r == 'abcfde'


def test_c5_r1():
    # [R1/normal] Decodifica string com caracteres maiúsculos e minúsculos misturados
    r = decode_cyclic('ibcAbC')
    assert type(r).__name__ == 'str'
    assert r == 'cibCAb'


def test_c6_r1():
    # [R1/normal] Decodifica string com espaços dentro dos grupos
    r = decode_cyclic('c a b')
    assert type(r).__name__ == 'str'
    assert r == 'ac  b'


def test_c7_r1():
    # [R1/normal] Decodifica string com caracteres especiais
    r = decode_cyclic('!@#$%&')
    assert type(r).__name__ == 'str'
    assert r == '#!@&$%'


def test_c8_r1():
    # [R1/normal] Decodifica string com grupo completo seguido de grupo parcial de 1 caractere
    r = decode_cyclic('bcaz')
    assert type(r).__name__ == 'str'
    assert r == 'abcz'


def test_c9_r1():
    # [R1/normal] Decodifica string com grupo completo seguido de grupo parcial de 2 caracteres
    r = decode_cyclic('bcaxy')
    assert type(r).__name__ == 'str'
    assert r == 'abcxy'


def test_c10_r1():
    # [R1/normal] Decodifica string com três grupos completos
    r = decode_cyclic('bcadefghi')
    assert type(r).__name__ == 'str'
    assert r == 'abcfdeigh'


def test_c11_r1():
    # [R1/fronteira] String vazia: deve retornar string vazia
    r = decode_cyclic('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/fronteira] String de 1 caractere (grupo parcial, não rotacionado)
    r = decode_cyclic('a')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c13_r1():
    # [R1/fronteira] String de 2 caracteres (grupo parcial, não rotacionado)
    r = decode_cyclic('ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c14_r1():
    # [R1/fronteira] String de 3 caracteres (limite exato de um grupo completo)
    r = decode_cyclic('abc')
    assert type(r).__name__ == 'str'
    assert r == 'cab'


def test_c15_r1():
    # [R1/fronteira] String de 4 caracteres (um grupo completo mais um caractere parcial)
    r = decode_cyclic('abcd')
    assert type(r).__name__ == 'str'
    assert r == 'cabd'


def test_c16_r1():
    # [R1/fronteira] String de 5 caracteres (um grupo completo mais dois caracteres parciais)
    r = decode_cyclic('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'cabde'


def test_c17_r1():
    # [R1/fronteira] String de 6 caracteres (limite exato de dois grupos completos)
    r = decode_cyclic('abcdef')
    assert type(r).__name__ == 'str'
    assert r == 'cabfde'


def test_c18_r1():
    # [R1/fronteira] String de 7 caracteres (dois grupos completos mais um parcial)
    r = decode_cyclic('abcdefg')
    assert type(r).__name__ == 'str'
    assert r == 'cabfdeg'


def test_c19_r1():
    # [R1/normal] Decodificação de string que é a codificação de uma string com caracteres repetidos
    r = decode_cyclic('aaabbb')
    assert type(r).__name__ == 'str'
    assert r == 'aaabbb'


def test_c20_r1():
    # [R1/normal] Decodifica string com caractere Unicode não ASCII dentro de um grupo
    r = decode_cyclic('éab')
    assert type(r).__name__ == 'str'
    assert r == 'béa'
