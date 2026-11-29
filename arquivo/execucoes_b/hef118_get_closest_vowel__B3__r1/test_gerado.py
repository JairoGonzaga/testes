"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef118_get_closest_vowel."""

import math

import pytest

from alvo import get_closest_vowel


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogal 'u' entre consoantes 'r' e 'g' no sufixo 'urt'
    r = get_closest_vowel('yogurt')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com letras maiúsculas: vogal 'U' entre 'L' e 'L'
    r = get_closest_vowel('FULL')
    assert type(r).__name__ == 'str'
    assert r == 'U'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring sem vogal entre consoantes: 'quick' só tem 'ui' adjacentes ao 'q' e ao 'c'
    r = get_closest_vowel('quick')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com palavra de duas letras, sem espaço para vogal interna
    r = get_closest_vowel('ab')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c5_r1():
    # [R1/normal] Vogal entre consoantes no meio da palavra: 'a' entre 'b' e 'c'
    r = get_closest_vowel('bac')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c6_r1():
    # [R1/normal] Duas vogais entre consoantes; deve retornar a mais à direita ('o' em 'cot' ao invés de 'a'... ) usando 'banana'
    r = get_closest_vowel('banana')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c7_r1():
    # [R1/normal] Vogais em sequência entre consoantes: 'ou' em 'cloud', retorna a vogal mais à direita que cumpre a condição
    r = get_closest_vowel('cloud')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c8_r1():
    # [R1/normal] Palavra composta só de consoantes, nenhuma vogal presente
    r = get_closest_vowel('rhythm')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c9_r1():
    # [R1/normal] Vogal entre consoantes perto do fim: 'e' entre 'n' e 'd' em 'bend'
    r = get_closest_vowel('bend')
    assert type(r).__name__ == 'str'
    assert r == 'e'


def test_c10_r1():
    # [R1/normal] Vogal maiúscula entre consoantes minúsculas, respeitando sensibilidade a caixa
    r = get_closest_vowel('hEllo')
    assert type(r).__name__ == 'str'
    assert r == 'E'


def test_c11_r1():
    # [R1/fronteira] Vogal na primeira posição não conta; palavra 'apple' tem 'a' inicial ignorado
    r = get_closest_vowel('apple')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/fronteira] Vogal na última posição não conta; palavra 'tree' tem vogal final ignorada
    r = get_closest_vowel('tree')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c13_r1():
    # [R1/fronteira] Única letra: não há consoantes em ambos os lados
    r = get_closest_vowel('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Única consoante, sem vogais
    r = get_closest_vowel('b')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/fronteira] Vogal entre duas consoantes no limite inferior de tamanho (três letras)
    r = get_closest_vowel('ptk')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/fronteira] String vazia: não há vogal a encontrar
    r = get_closest_vowel('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c17_r1():
    # [R1/fronteira] Duas vogais adjacentes sem consoante entre elas em posição interna
    r = get_closest_vowel('aeiou')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c18_r1():
    # [R1/fronteira] Vogal interna logo após uma vogal inicial, com consoantes nos extremos internos: 'a' em 'bab'
    r = get_closest_vowel('bab')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c19_r1():
    # [R1/fronteira] Vogal interna logo antes de uma vogal final, sem consoante imediatamente à direita
    r = get_closest_vowel('bca')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c21_r1():
    # [R1/invalida] Entrada contendo dígito: fora do domínio de letras inglesas declarado nas regras
    r = get_closest_vowel('ab1cd')
    assert type(r).__name__ == 'str'
    assert r == ''
