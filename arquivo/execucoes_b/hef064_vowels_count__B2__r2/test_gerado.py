"""Testes gerados pela condição B2 (agente v2) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogais a, e em 'abcde' (y ausente)
    assert vowels_count('abcde') == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas contam como vogais; Y final conta
    assert vowels_count('ACEDY') == 3


def test_c3_r1():
    # [R1/normal] String vazia não possui vogais
    assert vowels_count('') == 0


def test_c4_r1():
    # [R1/normal] Somente a vogal 'a'
    assert vowels_count('a') == 1


def test_c5_r1():
    # [R1/normal] Somente a vogal 'e'
    assert vowels_count('e') == 1


def test_c6_r1():
    # [R1/normal] Somente a vogal 'i'
    assert vowels_count('i') == 1


def test_c7_r1():
    # [R1/normal] Somente a vogal 'o'
    assert vowels_count('o') == 1


def test_c8_r1():
    # [R1/normal] Somente a vogal 'u'
    assert vowels_count('u') == 1


def test_c9_r1():
    # [R1/normal] Palavra com todas as cinco vogais
    assert vowels_count('aeiou') == 5


def test_c10_r1():
    # [R1/normal] Palavra sem nenhuma vogal nem Y
    assert vowels_count('bcdfg') == 0


def test_c11_r1():
    # [R1/normal] Vogais repetidas são contadas cada uma
    assert vowels_count('banana') == 3


def test_c12_r1():
    # [R1/normal] Maiúsculas em palavra mista
    assert vowels_count('HeLLo') == 2


def test_c13_r1():
    # [R1/fronteira] Y no final da palavra é contado como vogal
    assert vowels_count('by') == 1


def test_c14_r1():
    # [R1/fronteira] Y no meio da palavra não é vogal
    assert vowels_count('myth') == 0


def test_c15_r1():
    # [R1/fronteira] Y no início da palavra não é vogal
    assert vowels_count('yes') == 1


def test_c16_r1():
    # [R1/fronteira] Y maiúsculo no final conta como vogal
    assert vowels_count('PARTY') == 2


def test_c17_r1():
    # [R1/fronteira] Y no final mas com outras vogais: 'a' e 'y' final
    assert vowels_count('ay') == 2


def test_c18_r1():
    # [R1/fronteira] Somente Y: é o final da palavra, conta como vogal
    assert vowels_count('y') == 1


def test_c19_r1():
    # [R1/fronteira] Y no meio e no final: só o do final conta
    assert vowels_count('yyy') == 1


def test_c20_r1():
    # [R1/fronteira] Y duas vezes ao final de palavra: 'yy' possui um Y final
    assert vowels_count('ayy') == 1


def test_c21_r1():
    # [R1/normal] Palavra com Y final e vogais em maiúsculas e minúsculas
    assert vowels_count('aEiOuY') == 6


def test_c22_r1():
    # [R1/normal] Palavra com consoantes e uma vogal central
    assert vowels_count('strength') == 1


def test_c23_r1():
    # [R1/normal] Palavra longa com várias vogais e Y final
    assert vowels_count('supercalifragilisticexpialidocious') == 16


def test_c24_r1():
    # [R1/invalida] Entrada não-string (inteiro) deve gerar erro
    with pytest.raises(TypeError):
        vowels_count(123)
