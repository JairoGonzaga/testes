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
    # [R1/normal] Palíndromo par 'abccba' com espelhamento no centro
    assert is_palindrome('abccba') == True


def test_c7_r1():
    # [R1/normal] Palíndromo longo 'racecar'
    assert is_palindrome('racecar') == True


def test_c8_r1():
    # [R1/normal] Palíndromo 'madam' com início e fim iguais
    assert is_palindrome('madam') == True


def test_c9_r1():
    # [R1/normal] Não palíndromo onde só o primeiro e último diferem 'abca'
    assert is_palindrome('abca') == False


def test_c10_r1():
    # [R1/normal] Não palíndromo com diferença no meio 'abcdba'
    assert is_palindrome('abcdba') == False


def test_c11_r1():
    # [R1/normal] Duas letras iguais 'aa' é palíndromo
    assert is_palindrome('aa') == True


def test_c12_r1():
    # [R1/normal] Duas letras diferentes 'ab' não é palíndromo
    assert is_palindrome('ab') == False


def test_c13_r1():
    # [R1/fronteira] Caractere único é palíndromo
    assert is_palindrome('a') == True


def test_c14_r1():
    # [R1/fronteira] Caso limite: três letras com a primeira e última diferentes 'abc'
    assert is_palindrome('abc') == False


def test_c15_r1():
    # [R1/normal] Diferença de caixa 'Aba' não é palíndromo (comparação literal)
    assert is_palindrome('Aba') == False


def test_c16_r1():
    # [R1/normal] Espaço no meio 'a a' é palíndromo
    assert is_palindrome('a a') == True


def test_c17_r1():
    # [R1/normal] Espaço no início quebra simetria ' aba' não é palíndromo
    assert is_palindrome(' aba') == False


def test_c18_r1():
    # [R1/normal] Caracteres numéricos '12321' é palíndromo
    assert is_palindrome('12321') == True


def test_c19_r1():
    # [R1/normal] Caracteres numéricos '12345' não é palíndromo
    assert is_palindrome('12345') == False


def test_c20_r1():
    # [R1/normal] Caracteres acentuados 'ótó' é palíndromo
    assert is_palindrome('ótó') == True


def test_c21_r1():
    # [R1/normal] Palíndromo de comprimento par com letras distintas 'abbcba' não é palíndromo
    assert is_palindrome('abbcba') == False


def test_c22_r1():
    # [R1/invalida] Entrada não string (inteiro) deve levantar exceção
    with pytest.raises(TypeError):
        is_palindrome(12321)
