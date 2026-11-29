"""Testes gerados pela condição B (agente) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas vogais a, e, i, o, u em minúsculas
    assert vowels_count('abcde') == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e 'Y' no fim da palavra conta como vogal
    assert vowels_count('ACEDY') == 3


def test_c3_r1():
    # [R1/fronteira] String vazia não possui vogais
    assert vowels_count('') == 0


def test_c4_r1():
    # [R1/fronteira] Uma única vogal retorna 1
    assert vowels_count('a') == 1


def test_c5_r1():
    # [R1/fronteira] Uma única consoante retorna 0
    assert vowels_count('b') == 0


def test_c6_r1():
    # [R1/fronteira] 'y' sozinho está no final da palavra e conta como vogal
    assert vowels_count('y') == 1


def test_c7_r1():
    # [R1/normal] 'y' no meio da palavra não é vogal
    assert vowels_count('sysmy') == 1


def test_c8_r1():
    # [R1/normal] 'y' no início da palavra não é vogal
    assert vowels_count('yes') == 1


def test_c9_r1():
    # [R1/normal] 'Y' maiúsculo no final conta como vogal
    assert vowels_count('PSYCHY') == 2


def test_c10_r1():
    # [R1/normal] Palavra composta apenas por consoantes sem 'y' final retorna 0
    assert vowels_count('bcdfg') == 0


def test_c11_r1():
    # [R1/normal] Todas as cinco vogais em minúsculas são contadas
    assert vowels_count('aeiou') == 5


def test_c12_r1():
    # [R1/normal] Todas as cinco vogais em maiúsculas são contadas
    assert vowels_count('AEIOU') == 5


def test_c13_r1():
    # [R1/normal] Vogais repetidas são contadas cada uma
    assert vowels_count('banana') == 3


def test_c14_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas com 'Y' final
    assert vowels_count('AeIoUy') == 6
