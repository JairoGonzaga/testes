"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogal 'u' entre consoantes 'r' e 'g' perto da direita
    r = get_closest_vowel('yogurt')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com letras maiúsculas: vogal 'U' entre 'L' e 'L'
    r = get_closest_vowel('FULL')
    assert type(r).__name__ == 'str'
    assert r == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring sem vogal válida entre consoantes (vogais 'u' e 'i' estão em 'quick' formando 'ui' consecutivas)
    r = get_closest_vowel('quick')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com palavra de duas letras: nenhuma vogal interna possível
    r = get_closest_vowel('ab')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c5_r1():
    # [R1/fronteira] Palavra vazia: não há vogal entre consoantes
    r = get_closest_vowel('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c6_r1():
    # [R1/fronteira] Palavra de uma letra consoante: sem vogal
    r = get_closest_vowel('b')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c7_r1():
    # [R1/fronteira] Palavra de uma letra vogal: vogal no início não conta
    r = get_closest_vowel('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c8_r1():
    # [R1/fronteira] Vogal na primeira posição não conta, mesmo cercada de consoantes à direita
    r = get_closest_vowel('ebc')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c9_r1():
    # [R1/fronteira] Vogal na última posição não conta, mesmo precedida de consoante
    r = get_closest_vowel('bca')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c10_r1():
    # [R1/fronteira] Vogal interna com consoantes dos dois lados (menor caso válido de 3 letras)
    r = get_closest_vowel('bab')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c11_r1():
    # [R1/fronteira] Vogal interna à esquerda da consoante inicial: vogal na 2ª posição com consoante antes e depois
    r = get_closest_vowel('bob')
    assert type(r).__name__ == 'str'
    assert r == 'o'


def test_c13_r1():
    # [R1/normal] Vogal mais próxima da direita entre várias candidatas
    r = get_closest_vowel('abcdefg')
    assert type(r).__name__ == 'str'
    assert r == 'e'


def test_c14_r1():
    # [R1/normal] Vogais consecutivas não estão entre duas consoantes: deve ignorar 'ae' e buscar outra
    r = get_closest_vowel('bcaedb')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/normal] Vogal maiúscula entre consoantes minúsculas (sensível a caixa)
    r = get_closest_vowel('bAb')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c16_r1():
    # [R1/normal] Vogal minúscula entre consoantes maiúsculas (sensível a caixa)
    r = get_closest_vowel('BaB')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c17_r1():
    # [R1/normal] Palavra somente com vogais: nenhuma vogal entre consoantes
    r = get_closest_vowel('aeiou')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c18_r1():
    # [R1/normal] Palavra somente com consoantes: nenhuma vogal
    r = get_closest_vowel('bcdfg')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c19_r1():
    # [R1/fronteira] Vogal interna isolada por consoantes com vogal inicial e final não contando
    r = get_closest_vowel('abcdea')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c20_r1():
    # [R1/normal] Vogal maiúscula 'O' entre consoantes perto da direita
    r = get_closest_vowel('TOP')
    assert type(r).__name__ == 'str'
    assert r == 'O'


def test_c21_r1():
    # [R1/normal] Palavra longa com vogal válida apenas à esquerda
    r = get_closest_vowel('strengthen')
    assert type(r).__name__ == 'str'
    assert r == 'e'
