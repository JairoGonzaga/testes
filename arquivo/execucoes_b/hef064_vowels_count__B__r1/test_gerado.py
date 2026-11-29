"""Testes gerados pela condição B (agente) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas vogais a, e, i, o, u em minúsculas
    assert vowels_count('abcde') == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e 'Y' no final contam como vogal
    assert vowels_count('ACEDY') == 3


def test_c3_r1():
    # [R1/normal] String vazia não possui vogais
    assert vowels_count('') == 0


def test_c4_r1():
    # [R1/normal] Palavra formada somente por consoantes retorna zero
    assert vowels_count('bcdfg') == 0


def test_c5_r1():
    # [R1/normal] Todas as cinco vogais em minúsculas são contadas
    assert vowels_count('aeiou') == 5


def test_c6_r1():
    # [R1/normal] Todas as cinco vogais em maiúsculas são contadas
    assert vowels_count('AEIOU') == 5


def test_c7_r1():
    # [R1/normal] Vogais repetidas são contadas cada uma
    assert vowels_count('banana') == 3


def test_c8_r1():
    # [R1/fronteira] 'y' no final da palavra (minúsculo) é contado como vogal
    assert vowels_count('candy') == 2


def test_c9_r1():
    # [R1/fronteira] 'Y' maiúsculo no final da palavra é contado como vogal
    assert vowels_count('PONY') == 2


def test_c10_r1():
    # [R1/fronteira] 'y' que não está no final não é contado como vogal
    assert vowels_count('yellow') == 2


def test_c11_r1():
    # [R1/fronteira] 'y' no meio da palavra não é contado como vogal
    assert vowels_count('rhythm') == 0


def test_c12_r1():
    # [R1/fronteira] Palavra composta apenas por 'y' — ele está no final, logo conta como vogal
    assert vowels_count('y') == 1


def test_c13_r1():
    # [R1/fronteira] Palavra com 'y' como único caractere não vogal além de vogais no meio
    assert vowels_count('yay') == 2


def test_c14_r1():
    # [R1/normal] Palavra mista com maiúsculas e minúsculas e 'y' final
    assert vowels_count('hEllO wOrLd') == 3
