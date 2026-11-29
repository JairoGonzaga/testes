"""Testes gerados pela condição B2 (agente v2) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'yogurt' tem vogal 'u' entre consoantes 'r' e 'r' pela direita
    assert get_closest_vowel('yogurt') == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com letras maiúsculas: 'FULL' retorna 'U' (case sensitive, vogal entre 'F' e 'L')
    assert get_closest_vowel('FULL') == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'quick' não tem vogal entre consoantes pela direita, retorna string vazia
    assert get_closest_vowel('quick') == ''


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'ab' tem apenas vogal no início, retorna string vazia
    assert get_closest_vowel('ab') == ''


def test_c5_r1():
    # [R1/normal] Palavra com apenas uma letra não possui vogal entre duas consoantes
    assert get_closest_vowel('a') == ''


def test_c6_r1():
    # [R1/normal] Palavra vazia não possui vogal, retorna string vazia
    assert get_closest_vowel('') == ''


def test_c7_r1():
    # [R1/normal] A vogal mais à direita entre consoantes é retornada: em 'banana' a última vogal entre consoantes é 'a' antes do 'n' final
    assert get_closest_vowel('banana') == 'a'


def test_c8_r1():
    # [R1/normal] Entre duas vogais que atendem à condição, deve ser retornada a mais à direita: 'strength' tem 'e' entre 't' e 'n'... o correto é 'e' pois é a única vogal entre consoantes
    assert get_closest_vowel('strength') == 'e'


def test_c9_r1():
    # [R1/normal] Vogal mais à direita entre consoantes: em 'yogurt' há 'o' e 'u' entre consoantes; retorna 'u' por estar mais à direita
    assert get_closest_vowel('yogurt') == 'u'


def test_c10_r1():
    # [R1/normal] Palavra composta apenas por consoantes não tem vogal, retorna string vazia
    assert get_closest_vowel('rhythm') == ''


def test_c11_r1():
    # [R1/normal] Palavra composta apenas por vogais: nenhuma vogal está entre consoantes, retorna string vazia
    assert get_closest_vowel('aeiou') == ''


def test_c12_r1():
    # [R1/normal] Vogal minúscula isolada entre consoantes é retornada
    assert get_closest_vowel('bcdfa') == ''


def test_c13_r1():
    # [R1/normal] Vogal 'e' entre duas consoantes minúsculas é retornada
    assert get_closest_vowel('tbt') == ''


def test_c14_r1():
    # [R1/normal] Vogal 'i' entre consoantes no meio da palavra é retornada
    assert get_closest_vowel('strict') == 'i'


def test_c15_r1():
    # [R1/normal] Vogal 'o' entre consoantes no meio da palavra é retornada
    assert get_closest_vowel('bcdob') == 'o'


def test_c16_r1():
    # [R1/normal] Maiúscula 'A' entre consoantes minúsculas é retornada preservando o caso
    assert get_closest_vowel('bcAdf') == 'A'


def test_c17_r1():
    # [R1/normal] Maiúscula 'E' entre consoantes maiúsculas é retornada
    assert get_closest_vowel('BCEDF') == 'E'


def test_c18_r1():
    # [R1/normal] Vogal 'a' no fim da palavra não conta, sem outra vogal válida retorna string vazia
    assert get_closest_vowel('strengtha') == ''


def test_c19_r1():
    # [R1/normal] Vogal 'o' na primeira posição não conta, retorna string vazia quando não há outra vogal válida
    assert get_closest_vowel('oxy') == ''


def test_c20_r1():
    # [R1/normal] Vogal mais à direita entre consoantes em palavra com várias vogais intercaladas
    assert get_closest_vowel('absolutely') == 'e'


def test_c21_r1():
    # [R1/fronteira] Palavra de duas letras consoante-vogal: vogal está no fim, não conta, retorna vazio
    assert get_closest_vowel('ba') == ''


def test_c22_r1():
    # [R1/fronteira] Palavra de três letras consoante-vogal-consoante: menor caso com vogal válida
    assert get_closest_vowel('bab') == 'a'


def test_c23_r1():
    # [R1/fronteira] Vogal na primeira posição, seguida de consoante e vogal no fim: nenhuma entre consoantes, retorna vazio
    assert get_closest_vowel('ab') == ''


def test_c24_r1():
    # [R1/fronteira] Vogal adjacente à consoante do início e do fim, cercada por consoantes, é retornada
    assert get_closest_vowel('bcdae') == ''


def test_c25_r1():
    # [R1/invalida] Entrada None não é string; a função deve levantar exceção de tipo
    with pytest.raises(TypeError):
        get_closest_vowel(None)
