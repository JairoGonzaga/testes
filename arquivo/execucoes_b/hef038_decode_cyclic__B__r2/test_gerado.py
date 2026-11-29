"""Testes gerados pela condição B (agente) para hef038_decode_cyclic."""

import math

import pytest

from alvo import decode_cyclic


def test_c1_r1():
    # [R1/normal] Decodifica string codificada com encode_cyclic de tamanho múltiplo de 3 ('abc' -> 'bca' -> 'abc')
    assert decode_cyclic('bca') == 'abc'


def test_c2_r1():
    # [R1/normal] Decodifica string de múltiplos grupos completos de três caracteres
    assert decode_cyclic('bcaefd') == 'abcdef'


def test_c3_r1():
    # [R1/fronteira] String vazia decodifica para string vazia
    assert decode_cyclic('') == ''


def test_c4_r1():
    # [R1/fronteira] Um único caractere (grupo incompleto) permanece inalterado
    assert decode_cyclic('a') == 'a'


def test_c5_r1():
    # [R1/fronteira] Dois caracteres (grupo incompleto) permanecem inalterados
    assert decode_cyclic('ab') == 'ab'


def test_c6_r1():
    # [R1/fronteira] Grupo completo seguido de grupo incompleto de 1 caractere: apenas o grupo completo é revertido
    assert decode_cyclic('bcaz') == 'abcz'


def test_c7_r1():
    # [R1/fronteira] Grupo completo seguido de grupo incompleto de 2 caracteres
    assert decode_cyclic('bcaxy') == 'abcxy'


def test_c8_r1():
    # [R1/normal] Caracteres repetidos dentro de um grupo são revertidos corretamente
    assert decode_cyclic('aaa') == 'aaa'


def test_c9_r1():
    # [R1/normal] Caracteres não alfabéticos (espaços e dígitos) são tratados como os demais
    assert decode_cyclic('2 1') == '12 '


def test_c10_r1():
    # [R1/normal] Decodificação de string codificada com encode_cyclic preserva o texto original (round-trip)
    assert decode_cyclic('bcaefdgihk') == 'abcdefghk'
