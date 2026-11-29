"""Testes gerados pela condição B2 (agente v2) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'abcde' tem vogais a e e
    assert vowels_count('abcde') == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'ACEDY' com maiúsculas e Y final como vogal
    assert vowels_count('ACEDY') == 3


def test_c3_r1():
    # [R1/normal] Todas as vogais minúsculas aeiou contam
    assert vowels_count('aeiou') == 5


def test_c4_r1():
    # [R1/normal] Todas as vogais maiúsculas AEIOU contam
    assert vowels_count('AEIOU') == 5


def test_c5_r1():
    # [R1/normal] Palavra sem vogais nem Y: consoantes apenas
    assert vowels_count('bcdfg') == 0


def test_c6_r1():
    # [R1/normal] Vogais repetidas são contadas cada uma
    assert vowels_count('banana') == 3


def test_c7_r1():
    # [R1/normal] Vogais misturadas em caixa alta e baixa
    assert vowels_count('HeLLo') == 2


def test_c8_r1():
    # [R1/normal] Y no meio da palavra não é vogal
    assert vowels_count('rhythm') == 0


def test_c9_r1():
    # [R1/normal] Y no meio não conta, mas vogais ao redor sim
    assert vowels_count('yoga') == 2


def test_c10_r1():
    # [R1/normal] Y minúsculo no final conta como vogal
    assert vowels_count('candy') == 2


def test_c11_r1():
    # [R1/normal] Y maiúsculo no final conta como vogal
    assert vowels_count('SKY') == 1


def test_c12_r1():
    # [R1/normal] Apenas Y: é final, então conta
    assert vowels_count('y') == 1


def test_c13_r1():
    # [R1/normal] Y no final com Y também no meio: só o final conta
    assert vowels_count('yyy') == 1


def test_c14_r1():
    # [R1/normal] Y final com vogal anterior
    assert vowels_count('day') == 2


def test_c15_r1():
    # [R1/normal] Palavra com Y no final e no meio
    assert vowels_count('mystery') == 2


def test_c16_r1():
    # [R1/fronteira] String vazia não tem vogais
    assert vowels_count('') == 0


def test_c17_r1():
    # [R1/fronteira] Um único caractere vogal
    assert vowels_count('a') == 1


def test_c18_r1():
    # [R1/fronteira] Um único caractere consoante
    assert vowels_count('b') == 0


def test_c19_r1():
    # [R1/fronteira] Y como última letra de palavra longa de consoantes: conta
    assert vowels_count('bcdfgy') == 1


def test_c20_r1():
    # [R1/fronteira] Y seguido de caractere não-letra: não está no fim da palavra
    assert vowels_count('ay ') == 1


def test_c21_r1():
    # [R1/normal] Palavra longa com vogais espalhadas
    assert vowels_count('supercalifragilisticexpialidocious') == 16
