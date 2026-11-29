"""Testes gerados pela condição B (agente) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica uma string com comprimento múltiplo de 3 que foi codificada por encode_cyclic (encode_cyclic('abc') == 'bca'; decodificar 'bca' deve voltar 'abc')
    assert decode_cyclic('bca') == 'abc'


def test_c2_r1():
    # [R1/normal] Decodifica uma string codificada com grupo final incompleto (encode_cyclic('abcde') == 'bcaed'; o grupo final 'de' de tamanho 2 não é alterado)
    assert decode_cyclic('bcaed') == 'abcde'


def test_c3_r1():
    # [R1/normal] Decodifica uma string codificada com um único grupo completo de tamanho 3 (encode_cyclic('xyz') == 'yzx')
    assert decode_cyclic('yzx') == 'xyz'


def test_c4_r1():
    # [R1/fronteira] String vazia: codificar e decodificar devolve a string vazia
    assert decode_cyclic('') == ''


def test_c5_r1():
    # [R1/fronteira] String de um caractere, menor que um grupo, não é alterada pela codificação nem pela decodificação
    assert decode_cyclic('a') == 'a'


def test_c6_r1():
    # [R1/fronteira] String de dois caracteres, menor que um grupo completo, permanece igual
    assert decode_cyclic('ab') == 'ab'


def test_c7_r1():
    # [R1/fronteira] String com exatamente 4 caracteres: apenas o primeiro grupo de 3 é decodificado e o caractere restante é preservado
    assert decode_cyclic('bcad') == 'abcd'


def test_c8_r1():
    # [R1/normal] Decodifica uma string longa com múltiplos grupos completos e um grupo final incompleto
    assert decode_cyclic('bcaecdfgfh') == 'abcdefghi'


def test_c9_r1():
    # [R1/normal] Decodifica string com caracteres não alfabéticos e espaços, preservando-os no grupo rotacionado
    assert decode_cyclic('1 2!') == '12 !'
