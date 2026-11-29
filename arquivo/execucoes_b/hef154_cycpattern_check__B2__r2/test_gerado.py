"""Testes gerados pela condição B2 (agente v2) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: segunda palavra não aparece nem em rotação na primeira
    assert cycpattern_check('abcd', 'abd') == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: segunda palavra é substring direta da primeira
    assert cycpattern_check('hello', 'ell') == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação de 'psus' ocorre em 'whassup'
    assert cycpattern_check('whassup', 'psus') == False


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: uma rotação de 'baa' ('aab') aparece em 'abab' ('aba' contido em 'abab' após rotação 'baa'->'aba')
    assert cycpattern_check('abab', 'baa') == True


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: rotações de 'eeff' não ocorrem em 'efef'
    assert cycpattern_check('efef', 'eeff') == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: rotação de 'simen' ('mensi'... 'ensim'... 'simen' contida) ocorre em 'himenss'
    assert cycpattern_check('himenss', 'simen') == True


def test_c7_r1():
    # [R1/normal] Segunda palavra igual à primeira: deve ser True
    assert cycpattern_check('abc', 'abc') == True


def test_c8_r1():
    # [R1/normal] Rotação de 'abc' ('cab') aparece no meio da primeira palavra
    assert cycpattern_check('xxcabyy', 'abc') == True


def test_c9_r1():
    # [R1/normal] Rotação de 'bca' ('abc') presente como substring em 'zzabczz'
    assert cycpattern_check('zzabczz', 'bca') == True


def test_c10_r1():
    # [R1/normal] Segunda palavra com caracteres que não aparecem na primeira
    assert cycpattern_check('abc', 'xyz') == False


def test_c11_r1():
    # [R1/normal] Segunda palavra maior que a primeira: não pode ocorrer como substring
    assert cycpattern_check('ab', 'abcd') == False


def test_c12_r1():
    # [R1/normal] Rotação da segunda palavra precisa cruzar o fim da primeira? Palavra 'ba' com 'ab' presente ao final de 'xab'
    assert cycpattern_check('xab', 'ba') == True


def test_c13_r1():
    # [R1/normal] Uma rotação de 'ab' ('ba') existe em 'bab'
    assert cycpattern_check('bab', 'ab') == True


def test_c14_r1():
    # [R1/normal] Caracteres iguais em quantidade insuficiente: 'aa' não ocorre em 'aba' nem em rotação
    assert cycpattern_check('aba', 'aa') == True


def test_c15_r1():
    # [R1/normal] Segunda palavra com caracteres repetidos que não ocorrem na primeira
    assert cycpattern_check('abcdef', 'aaa') == False


def test_c16_r1():
    # [R1/fronteira] Segunda palavra de um único caractere presente na primeira
    assert cycpattern_check('abc', 'b') == True


def test_c17_r1():
    # [R1/fronteira] Segunda palavra de um único caractere ausente na primeira
    assert cycpattern_check('abc', 'z') == False


def test_c18_r1():
    # [R1/fronteira] Segunda palavra vazia é substring de qualquer string
    assert cycpattern_check('abc', '') == True


def test_c19_r1():
    # [R1/fronteira] Ambas as palavras vazias
    assert cycpattern_check('', '') == True


def test_c20_r1():
    # [R1/fronteira] Primeira palavra vazia com segunda não vazia
    assert cycpattern_check('', 'a') == False


def test_c21_r1():
    # [R1/fronteira] Segunda palavra com comprimento igual ao da primeira e rotação que coincide
    assert cycpattern_check('abc', 'cab') == True


def test_c22_r1():
    # [R1/invalida] Primeira entrada não é string (inteiro)
    with pytest.raises(TypeError):
        cycpattern_check(123, 'ab')
