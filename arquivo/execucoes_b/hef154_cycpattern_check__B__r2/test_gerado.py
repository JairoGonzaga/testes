"""Testes gerados pela condição B (agente) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Segunda palavra não é substring nem rotação presente na primeira (exemplo da docstring)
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
    # [R1/normal] Rotações de b não aparecem em a, apesar de letras comuns (exemplo da docstring)
    assert cycpattern_check('efef', 'eeff') == False


def test_c6_r1():
    # [R1/normal] Uma rotação de b ('simen' -> 'mens'/'ensi'...) aparece em a (exemplo da docstring)
    assert cycpattern_check('himenss', 'simen') == True


def test_c7_r1():
    # [R1/fronteira] Segunda palavra igual à primeira resulta em True
    assert cycpattern_check('abc', 'abc') == True


def test_c8_r1():
    # [R1/fronteira] Segunda palavra mais longa que a primeira não pode ser substring, logo False
    assert cycpattern_check('ab', 'abcd') == False


def test_c9_r1():
    # [R1/fronteira] Rotação que exige dar a volta no final de a (ex.: 'cda' é rotação de 'acd'... 'bca' está em 'abca')
    assert cycpattern_check('abca', 'cab') == True


def test_c10_r1():
    # [R1/fronteira] Segunda palavra vazia é substring de qualquer string
    assert cycpattern_check('abc', '') == True
