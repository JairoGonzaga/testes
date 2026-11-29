"""Testes gerados pela condição B2 (agente v2) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'u' entre 'g' e 'r' no lado direito da palavra
    assert get_closest_vowel('yogurt') == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com caixa alta: 'U' entre 'L' e 'L'
    assert get_closest_vowel('FULL') == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma vogal entre consoantes no lado direito, retorna string vazia
    assert get_closest_vowel('quick') == ''


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: palavra de duas letras, sem vogal válida, retorna string vazia
    assert get_closest_vowel('ab') == ''


def test_c5_r1():
    # [R1/normal] Vogal única entre duas consoantes no meio da palavra
    assert get_closest_vowel('bad') == 'a'


def test_c6_r1():
    # [R1/normal] Deve retornar a vogal mais à direita quando há mais de uma candidata entre consoantes
    assert get_closest_vowel('bamboo') == 'o'


def test_c7_r1():
    # [R1/normal] Vogal entre consoantes mais à direita, com vogais anteriores também entre consoantes
    assert get_closest_vowel('strengthen') == ''


def test_c8_r1():
    # [R1/normal] Vogal 'e' entre 'l' e 'p' no lado direito, ignorando vogais à esquerda
    assert get_closest_vowel('alpe') == 'e'


def test_c9_r1():
    # [R1/normal] Vogal minúscula 'i' entre consoantes 'n' e 'g' no lado direito
    assert get_closest_vowel('ring') == 'i'


def test_c10_r1():
    # [R1/normal] Caso sensível a caixa: 'O' maiúsculo entre consoantes minúsculas é retornado como 'O'
    assert get_closest_vowel('bOb') == 'O'


def test_c11_r1():
    # [R1/normal] Caso sensível a caixa: vogal minúscula entre consoantes maiúsculas é retornada em minúscula
    assert get_closest_vowel('BAt') == 'A'


def test_c12_r1():
    # [R1/normal] Palavra em que a única vogal interna está entre consoantes após vogal inicial
    assert get_closest_vowel('apple') == ''


def test_c13_r1():
    # [R1/fronteira] Vogal na primeira posição não conta, mesmo que seguida de consoantes
    assert get_closest_vowel('abc') == ''


def test_c14_r1():
    # [R1/fronteira] Vogal na última posição não conta, mesmo que precedida de consoantes
    assert get_closest_vowel('bca') == ''


def test_c15_r1():
    # [R1/fronteira] Vogal na segunda posição com consoante antes e depois é o menor caso válido
    assert get_closest_vowel('bab') == 'a'


def test_c16_r1():
    # [R1/fronteira] Vogal na penúltima posição não tem consoante à direita, logo não conta
    assert get_closest_vowel('abe') == ''


def test_c17_r1():
    # [R1/fronteira] Palavra de uma letra consoante não tem vogal válida
    assert get_closest_vowel('b') == ''


def test_c18_r1():
    # [R1/fronteira] Palavra de uma letra vogal não conta por estar no início e no fim
    assert get_closest_vowel('a') == ''


def test_c19_r1():
    # [R1/fronteira] Palavra vazia não contém vogal válida
    assert get_closest_vowel('') == ''


def test_c20_r1():
    # [R1/normal] Palavra somente com vogais não tem consoantes, retorna string vazia
    assert get_closest_vowel('aeiou') == ''


def test_c21_r1():
    # [R1/normal] Palavra somente com consoantes não tem vogais, retorna string vazia
    assert get_closest_vowel('bcdfg') == ''


def test_c22_r1():
    # [R1/normal] Vogal entre consoantes após sequência de vogais consecutivas à direita: a vogal isolada entre consoantes é retornada
    assert get_closest_vowel('aabbeecc') == 'e'
