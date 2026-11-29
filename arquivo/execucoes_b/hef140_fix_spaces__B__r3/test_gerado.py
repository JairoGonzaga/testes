"""Testes gerados pela condição B (agente) para hef140_fix_spaces."""

import math

import pytest

from alvo import fix_spaces


def test_c1_r1():
    # [R1/normal] String sem espaços é retornada inalterada
    assert fix_spaces('Example') == 'Example'


def test_c2_r1():
    # [R1/normal] Um único espaço é substituído por underscore
    assert fix_spaces('Example 1') == 'Example_1'


def test_c3_r1():
    # [R1/normal] Espaço no início é substituído por underscore
    assert fix_spaces(' Example 2') == '_Example_2'


def test_c4_r1():
    # [R1/normal] Três espaços consecutivos no meio são substituídos por um hífen
    assert fix_spaces(' Example   3') == '_Example-3'


def test_c5_r1():
    # [R1/fronteira] Exatamente dois espaços consecutivos são substituídos por dois underscores (limite de 'mais de 2')
    assert fix_spaces('a  b') == 'a__b'


def test_c6_r1():
    # [R1/fronteira] Exatamente três espaços consecutivos são substituídos por hífen (primeiro valor acima do limite)
    assert fix_spaces('a   b') == 'a-b'


def test_c7_r1():
    # [R1/normal] String vazia é retornada vazia
    assert fix_spaces('') == ''


def test_c8_r1():
    # [R1/normal] String composta apenas por um espaço é substituída por underscore
    assert fix_spaces(' ') == '_'


def test_c9_r1():
    # [R1/normal] Mais de três espaços consecutivos são todos substituídos por um único hífen
    assert fix_spaces('a     b') == 'a-b'


def test_c10_r1():
    # [R1/normal] Sequências de espaços consecutivos de tamanhos mistos são tratadas independentemente
    assert fix_spaces('a b   c  d') == 'a_b-c__d'
