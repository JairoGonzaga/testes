"""Testes gerados pela condição B2 (agente v2) para hef140_fix_spaces."""

import math

import pytest

from alvo import fix_spaces


def test_c1_r1():
    # [R1/normal] String sem espaços é devolvida inalterada
    assert fix_spaces('Example') == 'Example'


def test_c2_r1():
    # [R1/normal] Um único espaço no meio é substituído por underscore
    assert fix_spaces('Example 1') == 'Example_1'


def test_c3_r1():
    # [R1/normal] Espaço no início é substituído por underscore
    assert fix_spaces(' Example 2') == '_Example_2'


def test_c4_r1():
    # [R1/normal] Três espaços consecutivos no meio viram um único hífen
    assert fix_spaces(' Example   3') == '_Example-3'


def test_c5_r1():
    # [R1/normal] String vazia é devolvida como string vazia
    assert fix_spaces('') == ''


def test_c6_r1():
    # [R1/normal] Apenas um espaço vira underscore
    assert fix_spaces(' ') == '_'


def test_c7_r1():
    # [R1/normal] Dois espaços consecutivos viram dois underscores (não atingem o limite de mais de 2)
    assert fix_spaces('a  b') == 'a__b'


def test_c8_r1():
    # [R1/fronteira] Exatamente 2 espaços consecutivos no início: substituídos por underscores
    assert fix_spaces('  abc') == '__abc'


def test_c9_r1():
    # [R1/fronteira] Exatamente 3 espaços consecutivos (acima do limite de 2) viram hífen
    assert fix_spaces('a   b') == 'a-b'


def test_c10_r1():
    # [R1/normal] Quatro espaços consecutivos viram um hífen
    assert fix_spaces('a    b') == 'a-b'


def test_c11_r1():
    # [R1/normal] Cinco espaços consecutivos viram um hífen
    assert fix_spaces('a     b') == 'a-b'


def test_c12_r1():
    # [R1/normal] Sequência longa de espaços (10) no meio vira um único hífen
    assert fix_spaces('a          b') == 'a-b'


def test_c13_r1():
    # [R1/normal] Sequência de 3+ espaços no início vira hífen
    assert fix_spaces('   abc') == '-abc'


def test_c14_r1():
    # [R1/normal] Sequência de 3+ espaços no final vira hífen
    assert fix_spaces('abc   ') == 'abc-'


def test_c15_r1():
    # [R1/normal] Múltiplas sequências, uma com 2 e outra com 3+ espaços, são tratadas separadamente
    assert fix_spaces('a  b   c') == 'a__b-c'


def test_c16_r1():
    # [R1/normal] Duas sequências de 3+ espaços viram dois hífens
    assert fix_spaces('a   b   c') == 'a-b-c'


def test_c17_r1():
    # [R1/normal] Espaços simples separados por caracteres são todos substituídos por underscore
    assert fix_spaces('a b c d') == 'a_b_c_d'


def test_c18_r1():
    # [R1/normal] Apenas espaços (3) viram hífen
    assert fix_spaces('   ') == '-'


def test_c19_r1():
    # [R1/normal] Apenas dois espaços viram dois underscores
    assert fix_spaces('  ') == '__'


def test_c20_r1():
    # [R1/normal] Caracteres não-espaço (pontuação e dígitos) permanecem inalterados
    assert fix_spaces('a-b_c.1') == 'a-b_c.1'


def test_c21_r1():
    # [R1/normal] Tabulações/quebras de linha não são espaços e permanecem inalteradas
    assert fix_spaces('a\tb') == 'a\tb'
