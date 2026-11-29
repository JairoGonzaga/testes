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
    # [R1/normal] Espaço inicial isolado é substituído por underscore
    assert fix_spaces(' Example 2') == '_Example_2'


def test_c4_r1():
    # [R1/normal] Três espaços consecutivos (mais de 2) são substituídos por um único hífen
    assert fix_spaces(' Example   3') == '_Example-3'


def test_c5_r1():
    # [R1/fronteira] Exatamente 2 espaços consecutivos não são 'mais de 2', portanto cada espaço vira underscore
    assert fix_spaces('a  b') == 'a__b'


def test_c6_r1():
    # [R1/fronteira] Exatamente 3 espaços consecutivos (primeiro valor acima do limite) são substituídos por hífen
    assert fix_spaces('a   b') == 'a-b'


def test_c7_r1():
    # [R1/normal] Sequência longa de espaços consecutivos é substituída por um único hífen
    assert fix_spaces('a          b') == 'a-b'


def test_c8_r1():
    # [R1/normal] Múltiplos grupos de espaços: cada grupo é avaliado separadamente (2 viram underscores, 3 viram hífen)
    assert fix_spaces('a  b   c') == 'a__b-c'


def test_c9_r1():
    # [R1/normal] Espaços apenas no final seguem a mesma regra de substituição
    assert fix_spaces('Example ') == 'Example_'


def test_c10_r1():
    # [R1/normal] String vazia não contém espaços e é retornada vazia
    assert fix_spaces('') == ''


def test_c11_r1():
    # [R1/normal] String composta somente de 3 espaços é substituída por um hífen
    assert fix_spaces('   ') == '-'
