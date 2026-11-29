"""Testes gerados pela condição B (agente) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica uma string de comprimento múltiplo de 3 codificada por encode_cyclic (ex.: 'abc' codificado vira 'bca', decodificado volta para 'abc')
    assert decode_cyclic('bca') == 'abc'


def test_c2_r1():
    # [R1/normal] Decodifica múltiplos grupos completos de três caracteres
    assert decode_cyclic('bcaefd') == 'abcdef'


def test_c3_r1():
    # [R1/normal] Decodifica string cujo último grupo tem menos de 3 caracteres, que não foi rotacionado na codificação
    assert decode_cyclic('bcaef') == 'abcef'


def test_c4_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert decode_cyclic('') == ''


def test_c5_r1():
    # [R1/fronteira] String de um único caractere permanece inalterada
    assert decode_cyclic('a') == 'a'


def test_c6_r1():
    # [R1/fronteira] String de dois caracteres (grupo incompleto) permanece inalterada
    assert decode_cyclic('ab') == 'ab'


def test_c7_r1():
    # [R1/normal] Decodificação é a inversa de encode_cyclic para string de tamanho múltiplo de 3
    assert decode_cyclic('xyzuvw') == 'zxywuv'


def test_c8_r1():
    # [R1/normal] Decodifica string com caracteres numéricos e especiais preservando-os
    assert decode_cyclic('2 1!') == '12!'
