"""Testes gerados pela condição B2 (agente v2) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'yogurt' -> vogal 'u' entre consoantes 'r' e 'r', pela direita
    assert get_closest_vowel('yogurt') == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com maiúsculas: 'FULL' -> 'U' (case sensitive, vogal entre 'F' e 'L')
    assert get_closest_vowel('FULL') == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'quick' não tem vogal entre duas consoantes pela direita -> string vazia
    assert get_closest_vowel('quick') == ''


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'ab' sem consoantes ao redor de vogal -> string vazia
    assert get_closest_vowel('ab') == ''


def test_c5_r1():
    # [R1/normal] Vogal mais próxima pela direita: em 'banana' a última vogal entre consoantes é 'a' (entre 'n' e 'n')
    assert get_closest_vowel('banana') == 'a'


def test_c6_r1():
    # [R1/normal] Entre duas vogais candidatas, deve retornar a mais à direita: 'ceiling' tem 'i' entre 'l' e 'n'... verifica escolha pela direita em palavra com 'o' e 'u' entre consoantes
    assert get_closest_vowel('bouncer') == 'u'


def test_c7_r1():
    # [R1/normal] Vogal entre consoantes em palavra com maiúscula no meio: 'Hello' -> 'e' não está entre consoantes ('H' é consoante, 'e' seguido de 'l' consoante, 'l' e 'l' ... vogal 'e' tem 'H' antes, mas a regra exi
    assert get_closest_vowel('Hello') == ''


def test_c8_r1():
    # [R1/normal] Vogal maiúscula entre consoantes minúsculas: 'bAd' -> 'A' (case sensitive, consoantes 'b' e 'd')
    assert get_closest_vowel('bAd') == 'A'


def test_c9_r1():
    # [R1/normal] Vogal minúscula em palavra toda maiúscula não é reconhecida como vogal: 'bAD' -> 'A' (consoantes 'b' e 'D')
    assert get_closest_vowel('bAD') == 'A'


def test_c10_r1():
    # [R1/normal] Vogal minúscula entre consoantes maiúsculas: 'BEN' -> 'E'
    assert get_closest_vowel('BEN') == 'E'


def test_c11_r1():
    # [R1/normal] Palavra formada apenas por consoantes -> string vazia
    assert get_closest_vowel('rhythm') == ''


def test_c12_r1():
    # [R1/normal] Vogais consecutivas entre consoantes: 'strong' tem 'o' entre 'r' e 'n' -> 'o'
    assert get_closest_vowel('strong') == 'o'


def test_c13_r1():
    # [R1/normal] Sequência de vogais sem consoante entre elas não qualifica: 'beau' -> 'eau' não tem vogal isolada entre consoantes; 'b' seguido de 'e' e 'a','u' sem consoante final -> string vazia
    assert get_closest_vowel('beau') == ''


def test_c14_r1():
    # [R1/normal] Vogal de fronteira esquerda não conta: 'apple' -> 'a' no início não conta; 'p' 'p' 'l' ... vogal 'e' tem consoantes 'p' e 'l' -> 'e'
    assert get_closest_vowel('apple') == 'e'


def test_c15_r1():
    # [R1/fronteira] Vogal na primeira posição não conta: 'aBc' -> 'a' é a primeira letra, não é candidata -> string vazia
    assert get_closest_vowel('aBc') == ''


def test_c16_r1():
    # [R1/fronteira] Vogal na última posição não conta: 'bcdA' -> 'A' é a última letra -> string vazia
    assert get_closest_vowel('bcdA') == ''


def test_c17_r1():
    # [R1/fronteira] Menor caso válido: três letras consoante-vogal-consoante -> a vogal central
    assert get_closest_vowel('bob') == 'o'


def test_c18_r1():
    # [R1/fronteira] Duas letras consoante-vogal (vogal na última posição) -> string vazia
    assert get_closest_vowel('ba') == ''


def test_c19_r1():
    # [R1/fronteira] Palavra de uma letra -> string vazia
    assert get_closest_vowel('a') == ''


def test_c20_r1():
    # [R1/fronteira] Palavra vazia -> string vazia
    assert get_closest_vowel('') == ''


def test_c21_r1():
    # [R1/fronteira] Vogal entre consoantes próxima à direita, com vogal também à esquerda: 'iaba' não qualifica a vogal final; 'abe' -> 'b' consoante entre vogais, consoante 'b' não é vogal -> verifica que 'a' de 'iaba'
    assert get_closest_vowel('iaba') == ''


def test_c22_r1():
    # [R1/invalida] Entrada não string (int): comportamento não definido pelas regras, mas o tipo esperado é string; testa-se que não é aceito
    with pytest.raises(TypeError):
        get_closest_vowel(123)


def test_c23_r1():
    # [R1/invalida] Entrada None não é uma palavra válida
    with pytest.raises(TypeError):
        get_closest_vowel(None)
