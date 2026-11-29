"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: segunda palavra não aparece nem em rotação na primeira
    r = cycpattern_check('abcd', 'abd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: palavra b é substring direta de a
    r = cycpattern_check('hello', 'ell')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação de b aparece em a
    r = cycpattern_check('whassup', 'psus')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: rotação de b ('baa' -> 'aab'/'aba') aparece em a
    r = cycpattern_check('abab', 'baa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: rearranjo que não é rotação não é aceito
    r = cycpattern_check('efef', 'eeff')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: rotação 'simen'->'mens'/'ensi' etc. presente em a
    r = cycpattern_check('himenss', 'simen')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] b igual a a deve ser True (substring de si mesma)
    r = cycpattern_check('abc', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Rotação de b com 1 deslocamento à esquerda presente em a
    r = cycpattern_check('xbca', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Rotação de b onde o último caractere vai para o início (bca) presente em a
    r = cycpattern_check('zzbcazz', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Rotação de b no meio da palavra a, com sobreposição de caracteres repetidos
    r = cycpattern_check('aaxyz', 'yzx')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Palavra b é uma rotação, mas os caracteres de a estão em ordem diferente — False
    r = cycpattern_check('acb', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Mesmos caracteres de b espalhados em a sem formar rotação — False
    r = cycpattern_check('abxcd', 'bcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Palavra b de um único caractere presente em a
    r = cycpattern_check('abc', 'b')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] Palavra b de um único caractere ausente em a
    r = cycpattern_check('abc', 'z')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Palavra a de um único caractere igual a b
    r = cycpattern_check('a', 'a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Palavra a de um único caractere diferente de b
    r = cycpattern_check('a', 'b')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] b mais longa que a não pode ser substring — False
    r = cycpattern_check('ab', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] b de mesmo comprimento que a, rotação igual a a — True
    r = cycpattern_check('abc', 'cab')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] b igual à rotação de a (mesmo comprimento) mas rotacionada em outro sentido — False
    r = cycpattern_check('abc', 'bac')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] Palavra a vazia com b não vazia — não há substring possível, False
    r = cycpattern_check('', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] Palavra b vazia — string vazia é substring de qualquer string
    r = cycpattern_check('abc', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/invalida] Ambas as palavras vazias
    r = cycpattern_check('', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/normal] Palavras com maiúsculas e minúsculas diferentes — comparação sensível a caixa, False
    r = cycpattern_check('abc', 'BCA')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] Palavras com caracteres repetidos, rotação presente no final de a
    r = cycpattern_check('aaab', 'baa')
    assert type(r).__name__ == 'bool'
    assert r == True
