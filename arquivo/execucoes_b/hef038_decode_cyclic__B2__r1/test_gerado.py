"""Testes gerados pela condição B2 (agente v2) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica uma string de tamanho exatamente 3 que foi codificada com encode_cyclic (ABC -> BCA -> ABC)
    assert decode_cyclic('BCA') == 'ABC'


def test_c2_r1():
    # [R1/normal] Decodifica um grupo de 3 caracteres numéricos codificado previamente
    assert decode_cyclic('231') == '123'


def test_c3_r1():
    # [R1/normal] Decodifica duas letras minúsculas, grupo incompleto que não é alterado pela codificação
    assert decode_cyclic('ab') == 'ab'


def test_c4_r1():
    # [R1/normal] Decodifica um único caractere, que permanece inalterado
    assert decode_cyclic('a') == 'a'


def test_c5_r1():
    # [R1/fronteira] String vazia deve retornar string vazia
    assert decode_cyclic('') == ''


def test_c6_r1():
    # [R1/fronteira] Tamanho 4: primeiro grupo de 3 é decodificado e o grupo final de 1 caractere é preservado
    assert decode_cyclic('BCAd') == 'ABCd'


def test_c7_r1():
    # [R1/fronteira] Tamanho 5: grupo de 3 decodificado e grupo final de 2 caracteres preservado
    assert decode_cyclic('BCAde') == 'ABCde'


def test_c8_r1():
    # [R1/fronteira] Tamanho 6: dois grupos completos são decodificados independentemente
    assert decode_cyclic('BCAEFD') == 'ABCDEF'


def test_c9_r1():
    # [R1/fronteira] Tamanho 7: dois grupos completos e grupo final de 1 caractere
    assert decode_cyclic('BCAEFDg') == 'ABCDEFg'


def test_c10_r1():
    # [R1/normal] Decodifica string com espaços dentro de um grupo de 3
    assert decode_cyclic(' ab') == 'a b'


def test_c11_r1():
    # [R1/normal] Decodifica caracteres especiais em um grupo completo
    assert decode_cyclic('!@#') == '#!@'


def test_c12_r1():
    # [R1/normal] Decodifica caracteres acentuados em grupo completo
    assert decode_cyclic('éàç') == 'çéà'


def test_c13_r1():
    # [R1/normal] Round-trip: decodificar a codificação de um texto longo recupera o original
    assert decode_cyclic('ello, World! Testando decodificação.H') == 'Hello, World! Testando decodificação.'


def test_c14_r1():
    # [R1/normal] Decodifica uma string longa com múltiplos grupos completos
    assert decode_cyclic('BCAEFDHIGKLJ') == 'ABCDEFGHIJKL'


def test_c15_r1():
    # [R1/normal] Decodifica grupo de 3 caracteres iguais, resultado idêntico
    assert decode_cyclic('aaa') == 'aaa'


def test_c16_r1():
    # [R1/normal] Decodifica grupo com caractere de espaço no início e fim
    assert decode_cyclic(' a ') == 'a  '


def test_c17_r1():
    # [R1/normal] Round-trip com string de 2 caracteres (grupo incompleto)
    assert decode_cyclic('xy') == 'xy'


def test_c18_r1():
    # [R1/normal] Round-trip com string de 10 caracteres (3 grupos completos e 1 incompleto)
    assert decode_cyclic('bcadefghij') == 'abcdefghij'


def test_c19_r1():
    # [R1/normal] Round-trip com string contendo números e letras
    assert decode_cyclic('1a2b3c4d') == 'a1b2c3d4'


def test_c20_r1():
    # [R1/normal] Decodifica grupo de letras maiúsculas
    assert decode_cyclic('BCA') == 'ABC'


def test_c21_r1():
    # [R1/normal] Round-trip com string de tamanho 1 (fronteira inferior não vazia)
    assert decode_cyclic('z') == 'z'
