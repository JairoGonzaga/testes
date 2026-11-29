"""Testes gerados pela condição B2 (agente v2) para hef140_fix_spaces."""

import math

import pytest

from alvo import fix_spaces


def test_c1_r1():
    # [R1/normal] String sem espaços é devolvida inalterada
    assert fix_spaces('Example') == 'Example'


def test_c2_r1():
    # [R1/normal] Um único espaço é substituído por underscore
    assert fix_spaces('Example 1') == 'Example_1'


def test_c3_r1():
    # [R1/normal] Espaço inicial único vira underscore
    assert fix_spaces(' Example 2') == '_Example_2'


def test_c4_r1():
    # [R1/normal] Três espaços consecutivos (mais de 2) viram hífen
    assert fix_spaces(' Example   3') == '_Example-3'


def test_c5_r1():
    # [R1/normal] String vazia é devolvida como string vazia
    assert fix_spaces('') == ''


def test_c6_r1():
    # [R1/normal] Apenas um espaço vira underscore
    assert fix_spaces(' ') == '_'


def test_c7_r1():
    # [R1/normal] Dois espaços entre palavras viram dois underscores (não mais de 2)
    assert fix_spaces('a  b') == 'a__b'


def test_c8_r1():
    # [R1/normal] Múltiplos espaços isolados (cada um com um único espaço) são todos substituídos por underscore
    assert fix_spaces('a b c d') == 'a_b_c_d'


def test_c9_r1():
    # [R1/normal] Espaço no final de uma string com um único espaço vira underscore
    assert fix_spaces('Example ') == 'Example_'


def test_c10_r1():
    # [R1/normal] Dois espaços no início viram dois underscores
    assert fix_spaces('  Example') == '__Example'


def test_c11_r1():
    # [R1/fronteira] Limite inferior de 'mais de 2': exatamente 2 espaços consecutivos viram underscores (não hífen)
    assert fix_spaces('a  b') == 'a__b'


def test_c12_r1():
    # [R1/fronteira] Limite: 3 espaços consecutivos (primeiro valor acima do limite) viram hífen
    assert fix_spaces('a   b') == 'a-b'


def test_c13_r1():
    # [R1/normal] Quatro espaços consecutivos viram hífen
    assert fix_spaces('a    b') == 'a-b'


def test_c14_r1():
    # [R1/normal] Sequência longa de espaços consecutivos é substituída inteiramente por um único hífen
    assert fix_spaces('a          b') == 'a-b'


def test_c15_r1():
    # [R1/normal] Sequência de espaços consecutivos no início vira hífen
    assert fix_spaces('   Example') == '-Example'


def test_c16_r1():
    # [R1/normal] Sequência de espaços consecutivos no final vira hífen
    assert fix_spaces('Example   ') == 'Example-'


def test_c17_r1():
    # [R1/normal] Somente espaços (mais de 2) são substituídos por um hífen
    assert fix_spaces('   ') == '-'


def test_c18_r1():
    # [R1/normal] Combinação de espaço simples, sequência de 2 e sequência de 3 na mesma string
    assert fix_spaces('a b  c   d') == 'a_b__c-d'


def test_c19_r1():
    # [R1/normal] Espaços consecutivos misturados com palavras e múltiplos grupos acima do limite
    assert fix_spaces('x    y    z') == 'x-y-z'


def test_c20_r1():
    # [R1/normal] Outros caracteres (letras, dígitos, pontuação) permanecem inalterados
    assert fix_spaces('a-b_c.d 1!') == 'a-b_c.d_1!'


def test_c21_r1():
    # [R1/normal] Espaço isolado após hífen pré-existente é substituído por underscore
    assert fix_spaces('a- b') == 'a-_b'


def test_c22_r1():
    # [R1/invalida] Entrada não-string (None) não é um texto válido
    with pytest.raises(TypeError):
        fix_spaces(None)
