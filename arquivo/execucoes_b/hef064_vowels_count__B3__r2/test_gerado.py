"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: palavra com vogais no meio e 'e'; 'y' não final não conta
    r = vowels_count('abcde')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring em maiúsculas: 'Y' final conta como vogal
    r = vowels_count('ACEDY')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] String vazia não tem vogais
    r = vowels_count('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Apenas uma vogal minúscula
    r = vowels_count('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Apenas uma consoante, sem vogais
    r = vowels_count('b')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Apenas 'y' isolado: é o último caractere, então conta como vogal
    r = vowels_count('y')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Todas as cinco vogais minúsculas
    r = vowels_count('aeiou')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Todas as cinco vogais maiúsculas
    r = vowels_count('AEIOU')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] 'y' no meio da palavra não é vogal
    r = vowels_count('yyy')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/fronteira] 'y' no final após consoantes, em minúscula
    r = vowels_count('xy')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] 'y' no final de palavra com vogal antes
    r = vowels_count('ay')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/fronteira] 'y' no meio seguido de consoante não conta; 'y' final conta
    r = vowels_count('ysy')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Vogal na última posição versus 'y' na última posição
    r = vowels_count('ea')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] 'Y' maiúsculo no final conta como 'y'
    r = vowels_count('BY')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/normal] Palavra sem vogais nem 'y' final
    r = vowels_count('rhythm')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas com 'y' final
    r = vowels_count('PyThOn')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/normal] Vogais repetidas consecutivas
    r = vowels_count('aaaa')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c18_r1():
    # [R1/normal] Palavra com caracteres não alfabéticos e vogais
    r = vowels_count('a1e2')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/normal] Espaços não são vogais
    r = vowels_count('a e')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Palavra longa com várias vogais e 'y' final
    r = vowels_count('comunicacaoy')
    assert type(r).__name__ == 'int'
    assert r == 7
