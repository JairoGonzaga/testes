"""Testes gerados pela condição B (agente) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Texto sem nenhuma frase iniciada por 'I' deve retornar 0
    assert is_bored('Hello world') == 0


def test_c2_r1():
    # [R1/normal] Uma frase iniciada por 'I' entre outras frases deve contar 1
    assert is_bored('The sky is blue. The sun is shining. I love this weather') == 1


def test_c3_r1():
    # [R1/normal] Frases iniciadas por 'I' separadas por '.' devem ser contadas individualmente
    assert is_bored('I am here. I am there. You are gone.') == 2


def test_c4_r1():
    # [R1/normal] O delimitador '?' deve separar frases, contando a frase iniciada por 'I' após ele
    assert is_bored('Is it raining? I think so') == 1


def test_c5_r1():
    # [R1/normal] O delimitador '!' deve separar frases, contando a frase iniciada por 'I' após ele
    assert is_bored('Wow! I cannot believe it') == 1


def test_c6_r1():
    # [R1/normal] Misturando os três delimitadores, todas as frases iniciadas por 'I' são contadas
    assert is_bored('I start here! Are you ready? I am ready. Go now') == 2


def test_c7_r1():
    # [R1/fronteira] Palavra 'I' no meio da frase (não no início) não deve ser contada
    assert is_bored('Today I went home. Nothing else happened') == 0


def test_c8_r1():
    # [R1/fronteira] Palavra iniciada por 'I' mas que não é a palavra 'I' (ex.: 'Irene') não deve ser contada
    assert is_bored('Irene is here. It is late') == 0


def test_c9_r1():
    # [R1/fronteira] Texto vazio não contém frases iniciadas por 'I', deve retornar 0
    assert is_bored('') == 0


def test_c10_r1():
    # [R1/fronteira] Apenas a palavra 'I' como uma frase completa deve contar 1
    assert is_bored('I') == 1


def test_c11_r1():
    # [R1/fronteira] Frase iniciada por 'I' após delimitador seguido de espaço múltiplo deve ser contada
    assert is_bored('It rains.   I stay inside') == 1
