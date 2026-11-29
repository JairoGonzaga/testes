"""Testes gerados pela condição B2 (agente v2) para hef140_fix_spaces."""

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
    # [R1/normal] Dois espaços consecutivos (não mais que 2) são substituídos por underscores individuais
    assert fix_spaces('a  b') == 'a__b'


def test_c5_r1():
    # [R1/normal] Vários espaços isolados separados por letras são cada um substituído por underscore
    assert fix_spaces('a b c d') == 'a_b_c_d'


def test_c6_r1():
    # [R1/normal] Espaço final isolado é substituído por underscore
    assert fix_spaces('Example ') == 'Example_'


def test_c7_r1():
    # [R1/normal] Espaço inicial e final isolados são ambos substituídos
    assert fix_spaces(' Example ') == '_Example_'


def test_c8_r1():
    # [R1/normal] Espaços isolados em conjunto com letras e números são substituídos corretamente
    assert fix_spaces('x 1 y 2') == 'x_1_y_2'


def test_c9_r1():
    # [R1/fronteira] String vazia é retornada vazia (nenhum espaço a substituir)
    assert fix_spaces('') == ''


def test_c10_r1():
    # [R1/fronteira] String composta apenas de um espaço vira um underscore
    assert fix_spaces(' ') == '_'


def test_c11_r1():
    # [R1/fronteira] Exatamente 2 espaços consecutivos são tratados como não-sequência longa: viram 2 underscores (limite inferior de 'mais que 2')
    assert fix_spaces('a  b') == 'a__b'


def test_c12_r1():
    # [R1/fronteira] Exatamente 3 espaços consecutivos (primeiro valor acima de 2) são substituídos por um único hífen
    assert fix_spaces('a   b') == 'a-b'


def test_c13_r1():
    # [R1/normal] Sequência de 4 espaços consecutivos vira um único hífen
    assert fix_spaces('a    b') == 'a-b'


def test_c14_r1():
    # [R1/normal] Sequência longa de espaços no meio do texto é substituída por um hífen, sem alterar o restante
    assert fix_spaces('Example   3') == 'Example-3'


def test_c15_r1():
    # [R1/normal] Sequência longa de espaços no início combinada com espaço isolado no meio
    assert fix_spaces('  abc d') == '-abc_d'


def test_c16_r1():
    # [R1/normal] Sequência longa de espaços no final do texto é substituída por hífen
    assert fix_spaces('abc     ') == 'abc-'


def test_c17_r1():
    # [R1/normal] Duas sequências longas separadas por texto são cada uma substituída por um hífen
    assert fix_spaces('a   b    c') == 'a-b-c'


def test_c18_r1():
    # [R1/fronteira] Apenas espaços em quantidade acima de 2 (3 espaços) vira um único hífen
    assert fix_spaces('   ') == '-'


def test_c19_r1():
    # [R1/fronteira] Apenas 2 espaços sem outros caracteres viram dois underscores
    assert fix_spaces('  ') == '__'


def test_c20_r1():
    # [R1/normal] Mistura de sequência curta (2 espaços) e longa (3 espaços) na mesma string
    assert fix_spaces('a  b   c') == 'a__b-c'


def test_c21_r1():
    # [R1/invalida] Entrada não-string (None) deve gerar exceção ao ser processada
    with pytest.raises(TypeError):
        fix_spaces(None)


def test_c22_r1():
    # [R1/invalida] Entrada não-string (inteiro) deve gerar exceção ao ser processada
    with pytest.raises(TypeError):
        fix_spaces(123)
