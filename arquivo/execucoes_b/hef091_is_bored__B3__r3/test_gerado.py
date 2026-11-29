"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Exemplo da docstring sem nenhuma frase iniciada por 'I' (0 tédios)
    r = is_bored('Hello world')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com uma frase iniciada por 'I' (1 tédio)
    r = is_bored('The sky is blue. The sun is shining. I love this weather')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Duas frases iniciadas por 'I' separadas por '.' (2 tédios)
    r = is_bored('I am here. I am bored.')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c4_r1():
    # [R1/normal] Frase iniciada por 'I' terminada em '?' é contada
    r = is_bored('I wonder why? Nothing happens.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Frase iniciada por 'I' terminada em '!' é contada
    r = is_bored('It is fine! I am happy!')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Mistura de delimitadores '.', '?' e '!' com 'I' no início de cada frase
    r = is_bored('I go. I stay? I leave!')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Palavra 'I' no meio da frase não conta como tédio
    r = is_bored('Today I went home.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Frase começando com 'It' não é tédio, pois a palavra exata 'I' é exigida
    r = is_bored('It is raining. Itself is nice.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Frases iniciadas por 'I' sem nenhum delimitador final ainda contam como tédio
    r = is_bored('I am tired')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/fronteira] String vazia não contém frases, logo 0 tédios
    r = is_bored('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] Apenas a palavra 'I' sozinha é uma frase iniciada por 'I' (1 tédio)
    r = is_bored('I')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Apenas um delimitador sem palavras resulta em 0 tédios
    r = is_bored('.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] 'I' seguido imediatamente de delimitador ('I.') conta como frase iniciada por 'I'
    r = is_bored('I. You are nice.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Delimitadores consecutivos ('..') não geram frases vazias que contem como tédio
    r = is_bored('Hello.. I am here.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Espaços em branco iniciais antes de 'I' ainda caracterizam frase iniciada por 'I'
    r = is_bored('   I am here. Bye.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Palavra 'Ice' não é tédio mesmo começando com a letra 'I'
    r = is_bored('Ice is cold. Water is wet.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Palavra 'i' minúscula no início não é a palavra 'I' (case sensitive)
    r = is_bored('i am here. Bye.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] Muitas frases sem 'I' inicial resultam em 0 tédios
    r = is_bored('You run. She jumps. They sleep. We eat.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] Três frases iniciadas por 'I' em sequência (3 tédios)
    r = is_bored('I eat. I sleep. I dream.')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c20_r1():
    # [R1/normal] Frase iniciada por 'I' seguida de frase sem 'I' conta apenas a primeira
    r = is_bored('I am. You are not.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/invalida] Entrada com apenas espaços não contém frases, logo 0 tédios
    r = is_bored('     ')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/normal] Frase com 'I' seguida de vírgula ('I, you') ainda é frase iniciada por 'I'
    r = is_bored('I, you and me. Done.')
    assert type(r).__name__ == 'int'
    assert r == 0
