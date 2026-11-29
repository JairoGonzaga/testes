"""Testes gerados pela condição B (agente) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Segunda palavra não é substring nem rotação da primeira (exemplo da docstring)
    assert cycpattern_check('abcd', 'abd') == False


def test_c2_r1():
    # [R1/normal] Segunda palavra é substring direta da primeira (exemplo da docstring)
    assert cycpattern_check('hello', 'ell') == True


def test_c3_r1():
    # [R1/normal] Nenhuma rotação de b aparece em a (exemplo da docstring)
    assert cycpattern_check('whassup', 'psus') == False


def test_c4_r1():
    # [R1/normal] Uma rotação de b ('baa' -> 'aab'/'aba') aparece em a (exemplo da docstring)
    assert cycpattern_check('abab', 'baa') == True


def test_c5_r1():
    # [R1/normal] Caracteres presentes, mas nenhuma rotação forma substring (exemplo da docstring)
    assert cycpattern_check('efef', 'eeff') == False


def test_c6_r1():
    # [R1/normal] Rotação de b ('simen' -> 'mensi'... 'ensim' etc.) aparece em a (exemplo da docstring)
    assert cycpattern_check('himenss', 'simen') == True


def test_c7_r1():
    # [R1/fronteira] Segunda palavra igual à primeira: substring trivial
    assert cycpattern_check('abc', 'abc') == True


def test_c8_r1():
    # [R1/fronteira] Segunda palavra vazia é substring de qualquer string
    assert cycpattern_check('abc', '') == True


def test_c9_r1():
    # [R1/fronteira] Ambas as palavras vazias
    assert cycpattern_check('', '') == True


def test_c10_r1():
    # [R1/fronteira] Primeira palavra vazia com segunda não vazia não contém substring
    assert cycpattern_check('', 'a') == False


def test_c11_r1():
    # [R1/fronteira] Segunda palavra maior que a primeira não pode ser substring
    assert cycpattern_check('ab', 'abcd') == False


def test_c12_r1():
    # [R1/fronteira] Rotação que cruza o fim e o início da primeira palavra ('bca' em 'abcab' é substring direta; 'cab' em 'xcabx' via rotação de 'abc')
    assert cycpattern_check('xcax', 'abc') == False


def test_c13_r1():
    # [R1/normal] Rotação de b que aparece no meio da primeira palavra ('bca' rotação de 'abc' presente em 'zbcaz')
    assert cycpattern_check('zbcaz', 'abc') == True
