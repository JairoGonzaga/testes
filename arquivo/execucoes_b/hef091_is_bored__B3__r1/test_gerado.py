"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Exemplo da docstring sem nenhuma frase iniciada por 'I' (texto simples sem pontuação)
    r = is_bored('Hello world')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com uma frase iniciada por 'I' após frases em terceira pessoa
    r = is_bored('The sky is blue. The sun is shining. I love this weather')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Uma única frase iniciada por 'I' terminada em ponto
    r = is_bored('I am bored.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] Duas frases iniciadas por 'I' separadas por ponto
    r = is_bored('I am bored. I want to sleep.')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c5_r1():
    # [R1/normal] Frase iniciada por 'I' delimitada por '?'
    r = is_bored('Are you there? I think so?')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Frase iniciada por 'I' delimitada por '!'
    r = is_bored('Wow! I am so happy!')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Mistura de delimitadores '.', '?' e '!' com uma frase iniciada por 'I'
    r = is_bored('You win. Did I? Yes! I did.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] Palavra 'I' dentro da frase (não no início) não deve contar
    r = is_bored('Today I went out. Yesterday it rained.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Palavra que apenas começa com 'I' (ex.: 'Island') não deve ser contada como boredom
    r = is_bored('Island is nice. Ideas flow.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Frases iniciadas por 'I' em sequência com 'I' no meio de outras frases
    r = is_bored('I like cats. Dogs are fine. I hate rain. Snow is cold.')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/fronteira] String vazia: nenhuma frase, resultado zero
    r = is_bored('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Somente a palavra 'I' sem delimitador final
    r = is_bored('I')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Somente o delimitador '.' sem palavras
    r = is_bored('.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Frase iniciada por 'I' sem nenhum delimitador final no fim da string
    r = is_bored('The sun is up. I am awake')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Frase começando com 'I' precedida de espaços iniciais
    r = is_bored('   I am here.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Delimitadores consecutivos (frase vazia entre eles) não devem produzir contagem extra
    r = is_bored('Hi.. I am ok.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Palavra 'i' minúscula no início da frase não é a palavra 'I'
    r = is_bored('i am bored. The end.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] Frase iniciada por 'I' seguida apenas de espaços antes do delimitador
    r = is_bored('I . Nothing else.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/fronteira] Somente delimitadores sem texto: nenhuma boredom
    r = is_bored('?!?!')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/fronteira] Texto longo com muitas frases e apenas a última iniciada por 'I'
    r = is_bored('A. B. C. D. E. F. G. I end.')
    assert type(r).__name__ == 'int'
    assert r == 1
