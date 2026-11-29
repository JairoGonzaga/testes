"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica uma string de tamanho múltiplo de 3 codificada com encode_cyclic (grupo completo)
    r = decode_cyclic('bca')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c2_r1():
    # [R1/normal] Decodifica uma string com dois grupos completos
    r = decode_cyclic('bcaefd')
    assert type(r).__name__ == 'str'
    assert r == 'abcdef'


def test_c3_r1():
    # [R1/normal] Decodifica palavra simples de três letras
    r = decode_cyclic('ebc')
    assert type(r).__name__ == 'str'
    assert r == 'ceb'


def test_c4_r1():
    # [R1/normal] Decodifica string com dígitos codificada
    r = decode_cyclic('231')
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c5_r1():
    # [R1/normal] Decodifica string com caracteres especiais em grupo completo
    r = decode_cyclic('!a#')
    assert type(r).__name__ == 'str'
    assert r == '#!a'


def test_c6_r1():
    # [R1/normal] Decodifica string com espaços dentro de grupo completo
    r = decode_cyclic('a b')
    assert type(r).__name__ == 'str'
    assert r == 'ba '


def test_c7_r1():
    # [R1/normal] Decodifica string com três grupos completos
    r = decode_cyclic('bcadefghi')
    assert type(r).__name__ == 'str'
    assert r == 'abcfdeigh'


def test_c8_r1():
    # [R1/normal] Decodifica palavra codificada de cinco grupos completos
    r = decode_cyclic('bcaefdhigjk')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghijk'


def test_c9_r1():
    # [R1/fronteira] String vazia: deve retornar string vazia
    r = decode_cyclic('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c10_r1():
    # [R1/fronteira] Um caractere (grupo incompleto, não é alterado)
    r = decode_cyclic('a')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c11_r1():
    # [R1/fronteira] Dois caracteres (grupo incompleto, não é alterado)
    r = decode_cyclic('ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c12_r1():
    # [R1/fronteira] Quatro caracteres: um grupo completo mais um caractere restante
    r = decode_cyclic('abca')
    assert type(r).__name__ == 'str'
    assert r == 'caba'


def test_c13_r1():
    # [R1/fronteira] Cinco caracteres: grupo completo mais grupo incompleto de dois
    r = decode_cyclic('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'cabde'


def test_c14_r1():
    # [R1/fronteira] Seis caracteres: exatamente dois grupos completos
    r = decode_cyclic('abcdef')
    assert type(r).__name__ == 'str'
    assert r == 'cabfde'


def test_c15_r1():
    # [R1/fronteira] Sete caracteres: dois grupos completos mais um caractere
    r = decode_cyclic('abcdefg')
    assert type(r).__name__ == 'str'
    assert r == 'cabfdeg'


def test_c16_r1():
    # [R1/normal] Decodifica string com letras maiúsculas e minúsculas
    r = decode_cyclic('bcAeFd')
    assert type(r).__name__ == 'str'
    assert r == 'AbcdeF'


def test_c17_r1():
    # [R1/normal] Decodifica string com caractere Unicode em grupo completo
    r = decode_cyclic('éab')
    assert type(r).__name__ == 'str'
    assert r == 'béa'


def test_c18_r1():
    # [R1/normal] Decodifica grupo de caracteres repetidos
    r = decode_cyclic('aaa')
    assert type(r).__name__ == 'str'
    assert r == 'aaa'
