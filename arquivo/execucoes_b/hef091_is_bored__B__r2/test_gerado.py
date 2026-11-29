"""Testes gerados pela condição B (agente) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Texto sem nenhuma frase iniciada por 'I' deve retornar 0 (exemplo da docstring)
    assert is_bored('Hello world') == 0


def test_c2_r1():
    # [R1/normal] Uma frase iniciada por 'I' após frases delimitadas por '.' deve contar 1 (exemplo da docstring)
    assert is_bored('The sky is blue. The sun is shining. I love this weather') == 1


def test_c3_r1():
    # [R1/normal] Frase iniciada por 'I' delimitada por '?' deve ser contada
    assert is_bored('Is it raining? I think so') == 1


def test_c4_r1():
    # [R1/normal] Frase iniciada por 'I' delimitada por '!' deve ser contada
    assert is_bored('Wow! I cannot believe it') == 1


def test_c5_r1():
    # [R1/normal] Múltiplas frases iniciadas por 'I' devem ser todas contadas
    assert is_bored('I am bored. I want to sleep! I hate Mondays? I') == 4


def test_c6_r1():
    # [R1/fronteira] Palavra 'I' no meio de uma frase (não no início) não deve ser contada
    assert is_bored('Today I went home. The day was long') == 0


def test_c7_r1():
    # [R1/fronteira] Palavra iniciada por 'I' mas que não é a palavra 'I' (ex.: 'Imagine') não deve ser contada
    assert is_bored('Imagine a world. Ice is cold') == 0


def test_c8_r1():
    # [R1/fronteira] Texto vazio não contém frases iniciadas por 'I', retornando 0
    assert is_bored('') == 0
