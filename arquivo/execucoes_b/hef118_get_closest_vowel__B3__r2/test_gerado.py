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
    # [R1/normal] Exemplo da docstring em maiúsculas: vogal 'U' entre 'F' e 'L'
    r = get_closest_vowel('FULL')
    assert type(r).__name__ == 'str'
    assert r == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: não há vogal isolada entre consoantes, retorna vazio
    r = get_closest_vowel('quick')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: palavra de duas letras, sem vogal interna possível
    r = get_closest_vowel('ab')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c5_r1():
    # [R1/fronteira] Palavra de tamanho 3 com vogal no meio entre consoantes
    r = get_closest_vowel('bab')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c6_r1():
    # [R1/fronteira] Palavra de tamanho 3 com vogal no início: não conta
    r = get_closest_vowel('abc')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c7_r1():
    # [R1/fronteira] Palavra de tamanho 3 com vogal no fim: não conta
    r = get_closest_vowel('bca')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c8_r1():
    # [R1/fronteira] Palavra de tamanho 1 (apenas uma letra)
    r = get_closest_vowel('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c9_r1():
    # [R1/fronteira] Palavra vazia
    r = get_closest_vowel('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c10_r1():
    # [R1/normal] Vogal entre consoantes encontrada da direita: 'o' em 'ocho' perto do fim entre 'h' e 'c'? Caso com duas vogais candidatas, deve pegar a mais à direita
    r = get_closest_vowel('bobed')
    assert type(r).__name__ == 'str'
    assert r == 'e'


def test_c11_r1():
    # [R1/normal] Vogal maiúscula isolada entre consoantes minúsculas (sensibilidade a maiúsculas)
    r = get_closest_vowel('bAd')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c12_r1():
    # [R1/normal] Vogal minúscula cercada por consoantes maiúsculas: sensibilidade a caixa
    r = get_closest_vowel('BaD')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c13_r1():
    # [R1/normal] Duas vogais seguidas (vogal não isolada entre consoantes) não deve ser retornada
    r = get_closest_vowel('beau')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/normal] Vogal 'e' entre consoantes no meio de palavra longa, sem outras candidatas à direita
    r = get_closest_vowel('strength')
    assert type(r).__name__ == 'str'
    assert r == 'e'


def test_c15_r1():
    # [R1/normal] Palavra só com consoantes, retorna vazio
    r = get_closest_vowel('rhythm')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/normal] Palavra só com vogais, retorna vazio
    r = get_closest_vowel('aeiou')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c17_r1():
    # [R1/normal] Vogal 'i' entre consoantes em palavra mista com vogais também no início e no fim
    r = get_closest_vowel('aclima')
    assert type(r).__name__ == 'str'
    assert r == 'i'


def test_c18_r1():
    # [R1/fronteira] Vogal na penúltima posição com consoante antes e depois, sem nada à direita além da consoante final
    r = get_closest_vowel('xyzod')
    assert type(r).__name__ == 'str'
    assert r == 'o'


def test_c20_r1():
    # [R1/normal] Palavra longa com várias vogais isoladas; deve retornar a mais próxima do fim
    r = get_closest_vowel('abcdefgh')
    assert type(r).__name__ == 'str'
    assert r == 'e'
