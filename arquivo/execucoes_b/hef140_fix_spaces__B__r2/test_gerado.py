"""Testes gerados pela condição B (agente) para hef140_fix_spaces."""

import math

import pytest

from alvo import fix_spaces


def test_c1_r1():
    # [R1/normal] String sem espaços é retornada inalterada
    assert fix_spaces('Example') == 'Example'


def test_c2_r1():
    # [R1/normal] Um único espaço interno é substituído por underscore
    assert fix_spaces('Example 1') == 'Example_1'


def test_c3_r1():
    # [R1/normal] Espaço no início é substituído por underscore
    assert fix_spaces(' Example 2') == '_Example_2'


def test_c4_r1():
    # [R1/normal] Três espaços consecutivos (mais de 2) são substituídos por um único hífen
    assert fix_spaces(' Example   3') == '_Example-3'


def test_c5_r1():
    # [R1/fronteira] Exatamente dois espaços consecutivos não atingem o limite de 'mais de 2' e são substituídos por dois underscores
    assert fix_spaces('a  b') == 'a__b'


def test_c6_r1():
    # [R1/fronteira] Exatamente três espaços consecutivos (primeiro valor acima do limite) são substituídos por hífen
    assert fix_spaces('a   b') == 'a-b'


def test_c7_r1():
    # [R1/normal] Sequência longa de espaços consecutivos é substituída por um único hífen
    assert fix_spaces('a     b') == 'a-b'


def test_c8_r1():
    # [R1/normal] Várias sequências independentes: uma com mais de 2 espaços (hífen) e outra com 1 espaço (underscore)
    assert fix_spaces('a  b   c d') == 'a__b-c_d'


def test_c9_r1():
    # [R1/fronteira] String vazia não possui espaços e é retornada vazia
    assert fix_spaces('') == ''


def test_c10_r1():
    # [R1/fronteira] String composta apenas por um espaço é substituída por underscore
    assert fix_spaces(' ') == '_'


def test_c11_r1():
    # [R1/fronteira] String composta apenas por três espaços consecutivos é substituída por hífen
    assert fix_spaces('   ') == '-'
