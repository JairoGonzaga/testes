"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef048_is_palindrome."""

import math

import pytest

from alvo import is_palindrome


def test_c1_r1():
    # [R1/normal] String vazia é palíndromo (exemplo da docstring)
    r = is_palindrome('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Palíndromo ímpar simples 'aba' (exemplo da docstring)
    r = is_palindrome('aba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Caracteres todos iguais 'aaaaa' (exemplo da docstring)
    r = is_palindrome('aaaaa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Não palíndromo 'zbcd' (exemplo da docstring)
    r = is_palindrome('zbcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] Menor string não vazia com um único caractere é palíndromo
    r = is_palindrome('a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Palíndromo de comprimento par 'abba'
    r = is_palindrome('abba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] Dois caracteres iguais 'aa' é palíndromo
    r = is_palindrome('aa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Dois caracteres diferentes 'ab' não é palíndromo
    r = is_palindrome('ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Palíndromo mais longo 'racecar'
    r = is_palindrome('racecar')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Quase palíndromo que falha só no último caractere 'abca'
    r = is_palindrome('abca')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Quase palíndromo que falha só no caractere central 'abcdba'
    r = is_palindrome('abcdba')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Diferença de caixa 'Aba' não é palíndromo (comparação literal)
    r = is_palindrome('Aba')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Espaço no meio 'a b a' é palíndromo pois o espaço também é caractere
    r = is_palindrome('a b a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Espaço extra que quebra a simetria 'ab a'
    r = is_palindrome('ab a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Dígitos formando palíndromo '12321'
    r = is_palindrome('12321')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Dígitos não simétricos '12345'
    r = is_palindrome('12345')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Caracteres não alfanuméricos simétricos '!?!'
    r = is_palindrome('!?!')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Caracteres acentuados simétricos 'ana'
    r = is_palindrome('ana')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Palíndromo com caractere não ASCII 'é é'
    r = is_palindrome('é é')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Todos caracteres iguais de comprimento par 'aaaa'
    r = is_palindrome('aaaa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Duas letras diferentes, primeira igual à última em comprimento 3 'aba' vs 'abb' não palíndromo
    r = is_palindrome('abb')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] Palíndromo de comprimento 6 'abccba'
    r = is_palindrome('abccba')
    assert type(r).__name__ == 'bool'
    assert r == True
