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
    # [R1/fronteira] Um único caractere é palíndromo
    assert is_palindrome('a') == True


def test_c6_r1():
    # [R1/normal] Palíndromo par 'abba'
    assert is_palindrome('abba') == True


def test_c7_r1():
    # [R1/normal] Dois caracteres iguais 'aa' é palíndromo
    assert is_palindrome('aa') == True


def test_c8_r1():
    # [R1/fronteira] Dois caracteres diferentes 'ab' não é palíndromo
    assert is_palindrome('ab') == False


def test_c9_r1():
    # [R1/normal] Primeiro e último iguais mas meio diferente 'abca'
    assert is_palindrome('abca') == False


def test_c10_r1():
    # [R1/normal] Palíndromo longo 'racecar'
    assert is_palindrome('racecar') == True


def test_c11_r1():
    # [R1/normal] Palíndromo longo par 'amanaplanacanalpanama'
    assert is_palindrome('amanaplanacanalpanama') == True


def test_c12_r1():
    # [R1/normal] Quase palíndromo com último caractere trocado 'abcdcbx'
    assert is_palindrome('abcdcbx') == False


def test_c13_r1():
    # [R1/normal] Diferença apenas no caractere central 'abcxba'
    assert is_palindrome('abcxba') == False


def test_c14_r1():
    # [R1/fronteira] Três caracteres com ponta diferente 'abc'
    assert is_palindrome('abc') == False


def test_c15_r1():
    # [R1/normal] Palíndromo com letras maiúsculas e minúsculas diferentes 'Aba' não é palíndromo pela comparação exata
    assert is_palindrome('Aba') == False


def test_c16_r1():
    # [R1/normal] Palíndromo numérico em string '12321'
    assert is_palindrome('12321') == True


def test_c17_r1():
    # [R1/normal] Espaço no meio conta como caractere: 'a b a'
    assert is_palindrome('a b a') == True


def test_c18_r1():
    # [R1/normal] Espaço no meio assimétrico 'ab a' não é palíndromo
    assert is_palindrome('ab a') == False


def test_c19_r1():
    # [R1/normal] Caracteres não alfanuméricos 'a!a' é palíndromo
    assert is_palindrome('a!a') == True


def test_c20_r1():
    # [R1/fronteira] Duas letras iguais seguidas de outra diferente 'aab' não é palíndromo
    assert is_palindrome('aab') == False


def test_c21_r1():
    # [R1/normal] Palíndromo com caracteres unicode 'ação'? substituído por par simétrico 'éçé'
    assert is_palindrome('éçé') == True


def test_c22_r1():
    # [R1/normal] Par de caracteres unicode diferentes 'éç' não é palíndromo
    assert is_palindrome('éç') == False
