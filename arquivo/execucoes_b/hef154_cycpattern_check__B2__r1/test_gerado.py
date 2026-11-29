"""Testes gerados pela condição B2 (agente v2) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: segunda palavra não é substring nem rotação de 'abcd'
    assert cycpattern_check('abcd', 'abd') == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'ell' é substring direta de 'hello'
    assert cycpattern_check('hello', 'ell') == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'psus' não é substring nem rotação de 'whassup'
    assert cycpattern_check('whassup', 'psus') == False


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: rotação de 'baa' ('aab') ocorre em 'abab'
    assert cycpattern_check('abab', 'baa') == True


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'eeff' e suas rotações não ocorrem em 'efef'
    assert cycpattern_check('efef', 'eeff') == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: rotação 'simen' de 'mensi' não... 'simen' está em 'himenss' como rotação de 'mensi'? Caso oficial: retorno True
    assert cycpattern_check('himenss', 'simen') == True


def test_c7_r1():
    # [R1/normal] Segunda palavra igual à primeira: deve ser True
    assert cycpattern_check('abc', 'abc') == True


def test_c8_r1():
    # [R1/normal] Rotação de 'bca' (rotação de 'abc') ocorre em 'abcd'? 'bca' é substring de 'abca' -> True
    assert cycpattern_check('abca', 'bca') == True


def test_c9_r1():
    # [R1/normal] Rotação 'cab' de 'abc' ocorre em 'xcabx'
    assert cycpattern_check('xcabx', 'abc') == True


def test_c10_r1():
    # [R1/normal] Rotação 'cab' de 'abc' ocorre em 'xxcab'
    assert cycpattern_check('xxcab', 'bca') == True


def test_c11_r1():
    # [R1/normal] Nenhuma rotação de 'xyz' ocorre em 'abcdef'
    assert cycpattern_check('abcdef', 'xyz') == False


def test_c12_r1():
    # [R1/normal] Segunda palavra com caracteres diferentes, mas mesmo tamanho, não casa
    assert cycpattern_check('aaaa', 'ab') == False


def test_c13_r1():
    # [R1/fronteira] Segunda palavra mais longa que a primeira: não pode ser substring
    assert cycpattern_check('ab', 'abc') == False


def test_c14_r1():
    # [R1/fronteira] Segunda palavra de um caractere presente na primeira
    assert cycpattern_check('abc', 'b') == True


def test_c15_r1():
    # [R1/fronteira] Segunda palavra de um caractere ausente na primeira
    assert cycpattern_check('abc', 'z') == False


def test_c16_r1():
    # [R1/fronteira] Segunda palavra vazia é substring de qualquer string
    assert cycpattern_check('abc', '') == True


def test_c17_r1():
    # [R1/fronteira] Primeira palavra vazia com segunda não vazia
    assert cycpattern_check('', 'a') == False


def test_c18_r1():
    # [R1/fronteira] Ambas vazias
    assert cycpattern_check('', '') == True


def test_c19_r1():
    # [R1/normal] Rotação dupla: 'lo' + 'he'?? Rotação 'lohe' de 'hello' não ocorre; mas 'lloh' rotação de 'hell' ocorre em 'xlloh'? Caso: 'lohel' ocorre em 'helloxx' -> rotação 'ellho' de 'hello' ocorre em 'helloe'? C
    assert cycpattern_check('oloh', 'hlo') == True


def test_c20_r1():
    # [R1/normal] Maiúsculas diferem das minúsculas: sem correspondência
    assert cycpattern_check('ABC', 'abc') == False


def test_c21_r1():
    # [R1/invalida] Primeiro argumento não é string
    with pytest.raises(TypeError):
        cycpattern_check(123, 'ab')


def test_c22_r1():
    # [R1/invalida] Segundo argumento não é string
    with pytest.raises(TypeError):
        cycpattern_check('abc', None)
