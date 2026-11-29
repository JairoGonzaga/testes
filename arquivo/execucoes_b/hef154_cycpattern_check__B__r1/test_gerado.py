"""Testes gerados pela condição B (agente) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: segunda palavra não é substring nem rotação de 'abcd' (rotações de 'abd': 'abd','bda','dab')
    assert cycpattern_check('abcd', 'abd') == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'ell' é substring de 'hello'
    assert cycpattern_check('hello', 'ell') == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação de 'psus' é substring de 'whassup'
    assert cycpattern_check('whassup', 'psus') == False


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: uma rotação de 'baa' ('aab') é substring de 'abab'
    assert cycpattern_check('abab', 'baa') == True


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação de 'eeff' é substring de 'efef'
    assert cycpattern_check('efef', 'eeff') == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: rotação 'simen' de 'mensi'/'simen' aparece em 'himenss'
    assert cycpattern_check('himenss', 'simen') == True


def test_c7_r1():
    # [R1/fronteira] Segunda palavra igual à primeira: é substring de si mesma
    assert cycpattern_check('abc', 'abc') == True


def test_c8_r1():
    # [R1/fronteira] Segunda palavra vazia é substring de qualquer string
    assert cycpattern_check('abc', '') == True


def test_c9_r1():
    # [R1/fronteira] Primeira palavra vazia não contém uma segunda não vazia
    assert cycpattern_check('', 'a') == False


def test_c10_r1():
    # [R1/fronteira] Ambas vazias: a string vazia é substring da string vazia
    assert cycpattern_check('', '') == True


def test_c11_r1():
    # [R1/fronteira] Segunda palavra mais longa que a primeira não pode ser substring
    assert cycpattern_check('ab', 'abcd') == False


def test_c12_r1():
    # [R1/fronteira] Rotação que cruza o fim da primeira palavra para o início: 'bca' é rotação de 'abc' e 'bc' ... caso 'cab' (rotação de 'abc') não é substring de 'xabcx'? Verifica rotação 'bca' presente em 'bcaz'
    assert cycpattern_check('bcaz', 'abc') == True


def test_c13_r1():
    # [R1/invalida] Entrada não-string como primeiro argumento deve gerar erro de tipo
    with pytest.raises(TypeError):
        cycpattern_check(123, 'ab')
