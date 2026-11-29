"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef048_is_palindrome."""

import math

import pytest

from alvo import is_palindrome


def test_c1_r1():
    # [R1/fronteira] string vazia é palíndromo (exemplo da docstring)
    r = is_palindrome('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/fronteira] string de um único caractere é palíndromo
    r = is_palindrome('a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] palíndromo ímpar simples 'aba' (exemplo da docstring)
    r = is_palindrome('aba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] palíndromo de caracteres repetidos 'aaaaa' (exemplo da docstring)
    r = is_palindrome('aaaaa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] não palíndromo 'zbcd' (exemplo da docstring)
    r = is_palindrome('zbcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] palíndromo de comprimento par 'abba' (menor par não trivial)
    r = is_palindrome('abba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] duas letras iguais é palíndromo (menor par possível)
    r = is_palindrome('aa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] duas letras diferentes não é palíndromo (menor par possível)
    r = is_palindrome('ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] não palíndromo que difere só na última posição 'abca'
    r = is_palindrome('abca')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] não palíndromo que difere só na primeira posição 'baba' vs 'abba' - usa 'baa'
    r = is_palindrome('baa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] palíndromo mais longo 'racecar'
    r = is_palindrome('racecar')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] não palíndromo de comprimento ímpar 'abcde'
    r = is_palindrome('abcde')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] palíndromo com caracteres numéricos '12321'
    r = is_palindrome('12321')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] não palíndromo com caracteres numéricos '1234'
    r = is_palindrome('1234')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] diferença de maiúsculas/minúsculas quebra o palíndromo 'Aa'
    r = is_palindrome('Aa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] palíndromo com espaço no meio 'a b a'
    r = is_palindrome('a b a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] string com espaço inicial não é palíndromo ' aba'
    r = is_palindrome(' aba')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] palíndromo com caracteres especiais 'a!a'
    r = is_palindrome('a!a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] palíndromo de caracteres não ASCII 'ááá'
    r = is_palindrome('ááá')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] não palíndromo que se repete como prefixo 'aab'
    r = is_palindrome('aab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] palíndromo longo de comprimento par 'abccba'
    r = is_palindrome('abccba')
    assert type(r).__name__ == 'bool'
    assert r == True
