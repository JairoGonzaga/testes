"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: segunda palavra não é substring nem rotação (abcd/abd)
    r = cycpattern_check('abcd', 'abd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'ell' é substring de 'hello'
    r = cycpattern_check('hello', 'ell')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'psus' não ocorre em 'whassup' nem em suas rotações
    r = cycpattern_check('whassup', 'psus')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: rotação 'baa' de 'aab' ocorre em 'abab' (rotação 'aba' de 'baa'... 'aba' está em 'abab')
    r = cycpattern_check('abab', 'baa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'eeff' e suas rotações não ocorrem em 'efef'
    r = cycpattern_check('efef', 'eeff')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: rotação 'simen' de 'mensi' ... 'simen' ocorre em 'himenss' via rotação 'mens'+'i'
    r = cycpattern_check('himenss', 'simen')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Palavra igual à primeira: deve ser verdadeiro
    r = cycpattern_check('abc', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Segunda palavra é substring direta no início da primeira
    r = cycpattern_check('abcdef', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Segunda palavra é substring direta no fim da primeira
    r = cycpattern_check('abcdef', 'def')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Rotação de 1 posição da segunda palavra presente na primeira (bca de abc em xbcay)
    r = cycpattern_check('xbcay', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Rotação que cruza o fim e início da segunda palavra (cab de abc)
    r = cycpattern_check('zcabz', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Nenhuma rotação nem a palavra original ocorre (caracteres ausentes)
    r = cycpattern_check('xyzw', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Caracteres presentes mas em ordem que não forma rotação
    r = cycpattern_check('acb', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Segunda palavra de um único caractere presente na primeira
    r = cycpattern_check('hello', 'e')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Segunda palavra de um único caractere ausente na primeira
    r = cycpattern_check('hello', 'z')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Segunda palavra mais longa que a primeira: não pode ser substring
    r = cycpattern_check('ab', 'abcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Segunda palavra igual à primeira com um caractere a mais na primeira
    r = cycpattern_check('abcd', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Primeira palavra vazia e segunda não vazia
    r = cycpattern_check('', 'a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Segunda palavra vazia (substring trivial de qualquer string)
    r = cycpattern_check('abc', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/fronteira] Ambas as palavras vazias
    r = cycpattern_check('', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/fronteira] Rotação com caractere repetido: 'aab' rotaciona para 'aba' presente em 'xabay'
    r = cycpattern_check('xabay', 'aab')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Segunda palavra com todos os caracteres iguais presente na primeira
    r = cycpattern_check('aaaa', 'aa')
    assert type(r).__name__ == 'bool'
    assert r == True
