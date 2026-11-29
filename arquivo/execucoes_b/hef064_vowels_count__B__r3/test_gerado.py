"""Testes gerados pela condição B (agente) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas vogais a,e,i,o,u em minúsculas, 'y' no meio não conta
    assert vowels_count('abcde') == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas contam e 'Y' final é vogal
    assert vowels_count('ACEDY') == 3


def test_c3_r1():
    # [R1/normal] String vazia não possui vogais
    assert vowels_count('') == 0


def test_c4_r1():
    # [R1/normal] Palavra composta somente de consoantes retorna zero
    assert vowels_count('bcdfg') == 0


def test_c5_r1():
    # [R1/normal] Todas as cinco vogais em minúsculas são contadas
    assert vowels_count('aeiou') == 5


def test_c6_r1():
    # [R1/normal] Todas as cinco vogais em maiúsculas são contadas
    assert vowels_count('AEIOU') == 5


def test_c7_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas nas vogais é contada corretamente
    assert vowels_count('aEiOu') == 5


def test_c8_r1():
    # [R1/fronteira] 'y' minúsculo no fim da palavra conta como vogal
    assert vowels_count('sky') == 1


def test_c9_r1():
    # [R1/fronteira] 'Y' maiúsculo no fim da palavra conta como vogal
    assert vowels_count('SKY') == 1


def test_c10_r1():
    # [R1/fronteira] 'y' no meio da palavra não conta como vogal
    assert vowels_count('mystic') == 1


def test_c11_r1():
    # [R1/fronteira] 'y' isolado como palavra inteira é o último caractere e conta como vogal
    assert vowels_count('y') == 1


def test_c12_r1():
    # [R1/fronteira] Palavra formada só por 'y' no meio e fim: apenas o 'y' final conta
    assert vowels_count('yyy') == 1


def test_c13_r1():
    # [R1/fronteira] Vogal no início e no fim da palavra são ambas contadas
    assert vowels_count('abba') == 2


def test_c14_r1():
    # [R1/fronteira] Palavra com apenas uma vogal no meio
    assert vowels_count('b') == 0


def test_c15_r1():
    # [R1/normal] Palavra com muitas repetições de vogal é contada integralmente
    assert vowels_count('aaaaaaaaaa') == 10
