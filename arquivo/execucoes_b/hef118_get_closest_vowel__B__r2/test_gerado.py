"""Testes gerados pela condição B (agente) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'yogurt' tem a vogal 'u' entre consoantes 'g' e 'r', a mais à direita que satisfaz a condição
    assert get_closest_vowel('yogurt') == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'FULL' tem a vogal maiúscula 'U' entre 'F' e 'L', e a comparação é sensível a maiúsculas
    assert get_closest_vowel('FULL') == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'quick' não possui vogal entre duas consoantes (a 'u' é seguida de 'i', que é vogal), retornando string vazia
    assert get_closest_vowel('quick') == ''


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'ab' tem apenas duas letras, sem consoante em ambos os lados de qualquer vogal, retornando string vazia
    assert get_closest_vowel('ab') == ''


def test_c5_r1():
    # [R1/fronteira] Vogal no início da palavra não conta; 'a' seguida de consoantes não deve ser retornada
    assert get_closest_vowel('abc') == ''


def test_c6_r1():
    # [R1/fronteira] Vogal no final da palavra não conta; 'e' final não deve ser retornada
    assert get_closest_vowel('bce') == ''


def test_c7_r1():
    # [R1/fronteira] Vogal única entre duas consoantes deve ser retornada
    assert get_closest_vowel('bab') == 'a'


def test_c8_r1():
    # [R1/fronteira] Palavra de apenas uma vogal entre consoantes em uma palavra de três letras
    assert get_closest_vowel('bob') == 'o'


def test_c9_r1():
    # [R1/fronteira] Palavra formada somente por vogais não possui consoantes, retornando string vazia
    assert get_closest_vowel('aeiou') == ''


def test_c10_r1():
    # [R1/fronteira] Palavra formada somente por consoantes não possui vogais, retornando string vazia
    assert get_closest_vowel('bcdfg') == ''


def test_c11_r1():
    # [R1/normal] Entre vogais consecutivas, a vogal considerada deve estar entre duas consoantes; 'ea' em 'bread' não serve, mas 'e' não tem consoante à esquerda imediata válida, logo retorna string vazia
    assert get_closest_vowel('bread') == ''


def test_c12_r1():
    # [R1/normal] Duas vogais separadas por consoante: deve ser retornada a mais à direita que está entre consoantes
    assert get_closest_vowel('ancestor') == 'o'


def test_c13_r1():
    # [R1/normal] Vogal maiúscula entre consoantes minúsculas é reconhecida como vogal
    assert get_closest_vowel('bAd') == 'A'


def test_c14_r1():
    # [R1/normal] Vogal minúscula entre consoantes maiúsculas é reconhecida como vogal, mantendo o caso original
    assert get_closest_vowel('BaD') == 'a'


def test_c15_r1():
    # [R1/fronteira] String vazia não possui vogais, retornando string vazia
    assert get_closest_vowel('') == ''


def test_c16_r1():
    # [R1/fronteira] Palavra de uma única letra, que é vogal no início e no fim, não conta
    assert get_closest_vowel('a') == ''


def test_c17_r1():
    # [R1/fronteira] Palavra de uma única consoante não possui vogal
    assert get_closest_vowel('b') == ''
