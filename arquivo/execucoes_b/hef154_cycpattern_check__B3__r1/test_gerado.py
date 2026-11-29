"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef154_cycpattern_check."""

import math

import pytest

from alvo import cycpattern_check


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: segunda palavra não aparece em nenhuma rotação dentro da primeira
    r = cycpattern_check('abcd', 'abd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: substring direta presente na primeira palavra
    r = cycpattern_check('hello', 'ell')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma rotação de 'psus' ocorre em 'whassup'
    r = cycpattern_check('whassup', 'psus')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: rotação de 'baa' ('aab') aparece em 'abab' via cruzamento da fronteira
    r = cycpattern_check('abab', 'baa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'eeff' e suas rotações não ocorrem em 'efef'
    r = cycpattern_check('efef', 'eeff')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: rotação 'simen' de 'mensi' presente em 'himenss'
    r = cycpattern_check('himenss', 'simen')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Segunda palavra idêntica à primeira deve ser encontrada como substring
    r = cycpattern_check('abc', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Rotação de 1 posição (último caractere movido para frente) encontrada no meio da primeira palavra
    r = cycpattern_check('xcab', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Rotação de 2 posições encontrada na primeira palavra
    r = cycpattern_check('zzcabz', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Palavra 'b' de um único caractere presente em 'a' seguido de 'b'
    r = cycpattern_check('ab', 'b')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Caracter único ausente da primeira palavra deve retornar False
    r = cycpattern_check('abc', 'z')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Segunda palavra mais longa que a primeira não pode ser substring
    r = cycpattern_check('ab', 'abcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Segunda palavra com tamanho igual à primeira, mas diferente, e sem rotação compatível
    r = cycpattern_check('abc', 'xyz')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Primeira palavra vazia com segunda não vazia deve retornar False
    r = cycpattern_check('', 'a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Segunda palavra vazia é substring trivial de qualquer palavra
    r = cycpattern_check('abc', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Ambas as palavras vazias
    r = cycpattern_check('', '')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Rotação que ocorre exatamente no final da primeira palavra
    r = cycpattern_check('xxxbca', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Rotação que ocorre exatamente no início da primeira palavra
    r = cycpattern_check('cabxxx', 'abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] Palavra de tamanho 1 idêntica à primeira palavra de tamanho 1
    r = cycpattern_check('a', 'a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/fronteira] Palavra de tamanho 1 diferente da primeira de tamanho 1
    r = cycpattern_check('a', 'b')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Palavras com caracteres repetidos onde a rotação aparece somente em trecho intermediário
    r = cycpattern_check('aabbaa', 'baa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Segunda palavra com dois caracteres iguais e rotações sem ocorrência
    r = cycpattern_check('abcdef', 'aa')
    assert type(r).__name__ == 'bool'
    assert r == False
