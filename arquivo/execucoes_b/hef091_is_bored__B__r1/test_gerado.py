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
    # [R1/normal] Frase iniciada por 'I' após delimitador '?' deve ser contada
    assert is_bored('Is it raining? I think so') == 1


def test_c4_r1():
    # [R1/normal] Frase iniciada por 'I' após delimitador '!' deve ser contada
    assert is_bored('Wow! I am tired') == 1


def test_c5_r1():
    # [R1/normal] Frases iniciadas por 'I' separadas por delimitadores diferentes devem ser todas contadas
    assert is_bored('I like it. I hate it! I wonder? I am done') == 4


def test_c6_r1():
    # [R1/normal] Palavra 'I' ocorrendo no meio de uma frase (não no início) não deve ser contada
    assert is_bored('Today I went home') == 0


def test_c7_r1():
    # [R1/fronteira] Texto vazio não contém frases iniciadas por 'I', deve retornar 0
    assert is_bored('') == 0


def test_c8_r1():
    # [R1/fronteira] Apenas a palavra 'I' como frase única, sem delimitador final, deve contar 1
    assert is_bored('I') == 1


def test_c9_r1():
    # [R1/fronteira] Palavra começando com 'I' mas não sendo a palavra 'I' (ex.: 'Indeed') não deve ser contada
    assert is_bored('Indeed it is late. Itself is fine') == 0
