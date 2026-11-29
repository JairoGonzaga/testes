"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef048_is_palindrome."""

import math

import pytest

from alvo import is_palindrome


def test_c1_r1():
    # [R1/normal] string vazia e um palíndromo trivial (exemplo da docstring)
    r = is_palindrome('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] palíndromo ímpar simples (exemplo 'aba' da docstring)
    r = is_palindrome('aba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] string formada por caracteres iguais (exemplo 'aaaaa' da docstring)
    r = is_palindrome('aaaaa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] não palíndromo sem relação de simetria (exemplo 'zbcd' da docstring)
    r = is_palindrome('zbcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] menor string possível com um único caractere (palíndromo)
    r = is_palindrome('a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] duas letras iguais (palíndromo de comprimento par mínimo)
    r = is_palindrome('aa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] duas letras diferentes (menor não palíndromo)
    r = is_palindrome('ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] palíndromo de comprimento par maior que dois
    r = is_palindrome('abba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] palíndromo de comprimento ímpar com caractere central diferente
    r = is_palindrome('abcba')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] não palíndromo que difere só no último caractere
    r = is_palindrome('abca')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] não palíndromo que difere só no primeiro caractere
    r = is_palindrome('baca')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] palíndromo com letras maiúsculas e minúsculas misturadas (caso sensível)
    r = is_palindrome('Aba')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] palíndromo composto por dígitos
    r = is_palindrome('12321')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] não palíndromo numérico cujo reverso difere
    r = is_palindrome('1234')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] string com espaço no meio que é palíndromo pelos caracteres
    r = is_palindrome('a a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] string com espaço que quebra a simetria
    r = is_palindrome('ab a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] palíndromo com caracteres especiais simétricos
    r = is_palindrome('!@!')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] palíndromo com caracteres acentuados simétricos
    r = is_palindrome('ááá')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] string longa de letras iguais (palíndromo de comprimento maior)
    r = is_palindrome('aaaaaaaaaa')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] string longa não palíndroma com quase toda simetria
    r = is_palindrome('abcdefedcbx')
    assert type(r).__name__ == 'bool'
    assert r == False
