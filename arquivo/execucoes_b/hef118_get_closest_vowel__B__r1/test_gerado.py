"""Testes gerados pela condição B (agente) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogal 'u' entre consoantes 'g' e 'r' do lado direito de 'yogurt'
    assert get_closest_vowel('yogurt') == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com letras maiúsculas: vogal 'U' entre 'L' e 'L' em 'FULL' (sensível a maiúsculas/minúsculas)
    assert get_closest_vowel('FULL') == 'U'


def test_c3_r1():
    # [R1/normal] Nenhuma vogal entre duas consoantes do lado direito em 'quick': a vogal 'u' está entre 'q' e 'i', e 'i' é vogal, portanto não há vogal válida à direita
    assert get_closest_vowel('quick') == ''


def test_c4_r1():
    # [R1/fronteira] Palavra de duas letras: não há vogal entre consoantes, retorna string vazia
    assert get_closest_vowel('ab') == ''


def test_c5_r1():
    # [R1/fronteira] Vogal no início não conta: 'a' na primeira posição de 'apple' é ignorada; 'e' final também não conta
    assert get_closest_vowel('apple') == ''


def test_c6_r1():
    # [R1/fronteira] Vogal no final não conta: 'a' final de 'bca' não é considerada, retorna vazio
    assert get_closest_vowel('bca') == ''


def test_c7_r1():
    # [R1/normal] Vogal entre consoantes mais próxima da direita: em 'banana' a última vogal válida entre consoantes é 'a' na posição 3 (entre 'n' e 'n')
    assert get_closest_vowel('banana') == 'a'


def test_c8_r1():
    # [R1/fronteira] Palavra de três letras com vogal central entre consoantes
    assert get_closest_vowel('bcd') == ''


def test_c9_r1():
    # [R1/fronteira] Três letras consoante-vogal-consoante: a vogal central está entre consoantes
    assert get_closest_vowel('bab') == 'a'


def test_c10_r1():
    # [R1/normal] Palavra vazia não possui vogal entre consoantes, retorna string vazia
    assert get_closest_vowel('') == ''
