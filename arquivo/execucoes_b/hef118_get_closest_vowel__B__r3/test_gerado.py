"""Testes gerados pela condição B (agente) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogal entre consoantes pela direita em 'yogurt' retorna 'u'
    assert get_closest_vowel('yogurt') == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com letras maiúsculas: 'FULL' retorna 'U'
    assert get_closest_vowel('FULL') == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma vogal entre consoantes em 'quick' retorna string vazia
    assert get_closest_vowel('quick') == ''


def test_c4_r1():
    # [R1/fronteira] Palavra de duas letras sem vogal interna retorna string vazia
    assert get_closest_vowel('ab') == ''


def test_c5_r1():
    # [R1/fronteira] Vogal na primeira posição não conta: 'apple' não tem vogal entre consoantes válida, retorna string vazia
    assert get_closest_vowel('apple') == ''


def test_c6_r1():
    # [R1/fronteira] Vogal na última posição não conta: palavra terminando em vogal sem vogal interna válida retorna string vazia
    assert get_closest_vowel('tree') == ''


def test_c7_r1():
    # [R1/fronteira] Vogal exatamente entre duas consoantes na extremidade direita é encontrada: 'bcd' não tem vogal, mas 'bad' tem 'a' entre 'b' e 'd'
    assert get_closest_vowel('bad') == 'a'


def test_c8_r1():
    # [R1/normal] Entre duas vogais consecutivas sem consoante entre elas, a vogal não está entre duas consoantes e não é retornada; a vogal válida mais à direita é retornada
    assert get_closest_vowel('strongeau') == 'u'


def test_c9_r1():
    # [R1/normal] Entre várias vogais válidas, retorna a mais próxima do lado direito
    assert get_closest_vowel('yoghurt') == 'u'


def test_c10_r1():
    # [R1/normal] Diferenciação de caso: vogal minúscula entre consoantes maiúsculas não é reconhecida como a vogal maiúscula; a regra é sensível a maiúsculas e minúsculas, então 'bAd' retorna 'A'
    assert get_closest_vowel('bAd') == 'A'


def test_c11_r1():
    # [R1/normal] Palavra com vogal maiúscula entre consoantes minúsculas é retornada como maiúscula
    assert get_closest_vowel('bEd') == 'E'


def test_c12_r1():
    # [R1/fronteira] String vazia não contém vogal, retorna string vazia
    assert get_closest_vowel('') == ''


def test_c13_r1():
    # [R1/fronteira] Palavra de três letras consoante-vogal-consoante retorna a vogal central
    assert get_closest_vowel('cat') == 'a'


def test_c14_r1():
    # [R1/invalida] Entrada não string (None) não é tratada pela especificação; a função deve levantar exceção ao processar None
    with pytest.raises(TypeError):
        get_closest_vowel(None)
