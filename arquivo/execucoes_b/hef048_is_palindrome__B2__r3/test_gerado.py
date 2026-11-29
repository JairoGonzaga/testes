"""Testes gerados pela condição B2 (agente v2) para hef048_is_palindrome."""

import math

import pytest

from alvo import is_palindrome


def test_c1_r1():
    # [R1/normal] String vazia é palíndromo
    assert is_palindrome('') == True


def test_c2_r1():
    # [R1/normal] Palíndromo ímpar simples 'aba'
    assert is_palindrome('aba') == True


def test_c3_r1():
    # [R1/normal] Todos os caracteres iguais 'aaaaa'
    assert is_palindrome('aaaaa') == True


def test_c4_r1():
    # [R1/normal] Não palíndromo 'zbcd'
    assert is_palindrome('zbcd') == False


def test_c5_r1():
    # [R1/normal] Palíndromo par 'abba'
    assert is_palindrome('abba') == True


def test_c6_r1():
    # [R1/normal] Palíndromo longo 'racecar'
    assert is_palindrome('racecar') == True


def test_c7_r1():
    # [R1/normal] Palíndromo com 'ab' no início e fim 'abcba'
    assert is_palindrome('abcba') == True


def test_c8_r1():
    # [R1/normal] Quase palíndromo: último caractere diferente 'abca'
    assert is_palindrome('abca') == False


def test_c9_r1():
    # [R1/normal] Primeiro caractere diferente do último 'abcd'
    assert is_palindrome('abcd') == False


def test_c10_r1():
    # [R1/normal] Duas letras iguais 'aa' é palíndromo
    assert is_palindrome('aa') == True


def test_c11_r1():
    # [R1/normal] Duas letras diferentes 'ab' não é palíndromo
    assert is_palindrome('ab') == False


def test_c12_r1():
    # [R1/fronteira] Um único caractere é palíndromo
    assert is_palindrome('a') == True


def test_c13_r1():
    # [R1/fronteira] Caractere central diferente não invalida palíndromo ímpar 'aba' vs 'abc' (abc não é palíndromo)
    assert is_palindrome('abc') == False


def test_c14_r1():
    # [R1/fronteira] Dois caracteres mais internos diferentes 'abxba' é palíndromo, 'abxca' não é
    assert is_palindrome('abxca') == False


def test_c15_r1():
    # [R1/normal] Palíndromo com caracteres numéricos '12321'
    assert is_palindrome('12321') == True


def test_c16_r1():
    # [R1/normal] Diferença de maiúsculas/minúsculas torna 'Aba' não palíndromo
    assert is_palindrome('Aba') == False


def test_c17_r1():
    # [R1/normal] Palíndromo com caracteres especiais idênticos nas extremidades '!a!'
    assert is_palindrome('!a!') == True


def test_c18_r1():
    # [R1/normal] Espaço no meio sem simetria 'ab c' não é palíndromo
    assert is_palindrome('ab c') == False


def test_c19_r1():
    # [R1/normal] String de caracteres repetidos par 'xxxx' é palíndromo
    assert is_palindrome('xxxx') == True


def test_c20_r1():
    # [R1/normal] Palíndromo composto 'abcdcba'
    assert is_palindrome('abcdcba') == True


def test_c21_r1():
    # [R1/normal] Palíndromo com última metade invertida incorretamente 'abccda'
    assert is_palindrome('abccda') == False


def test_c22_r1():
    # [R1/normal] Caracteres unicode simétricos 'éé' é palíndromo
    assert is_palindrome('éé') == True
