"""Testes gerados pela condição B2 (agente v2) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' rotacionado por 4 posições (2×2) resulta em 'lm'
    assert encrypt('hi') == 'lm'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'asdfghjkl' resulta em 'ewhjklnop'
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'gf' resulta em 'kj'
    assert encrypt('gf') == 'kj'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'et' resulta em 'ix'
    assert encrypt('et') == 'ix'


def test_c5_r1():
    # [R1/normal] String vazia retorna string vazia
    assert encrypt('') == ''


def test_c6_r1():
    # [R1/normal] Um único caractere 'a' desloca 4 posições para 'e'
    assert encrypt('a') == 'e'


def test_c7_r1():
    # [R1/fronteira] Letra 'z' (última do alfabeto) dá a volta ao início: 'z' -> 'd'
    assert encrypt('z') == 'd'


def test_c8_r1():
    # [R1/fronteira] Letra 'w' (penúltimas posições antes do wrap-around) -> 'a'
    assert encrypt('w') == 'a'


def test_c9_r1():
    # [R1/fronteira] Letra 'v' (última antes do wrap de 4 posições) -> 'z'
    assert encrypt('v') == 'z'


def test_c10_r1():
    # [R1/fronteira] Letra 'y' com deslocamento de 4 posições -> 'c'
    assert encrypt('y') == 'c'


def test_c11_r1():
    # [R1/fronteira] Letra 'a' (primeira do alfabeto) -> 'e'
    assert encrypt('a') == 'e'


def test_c12_r1():
    # [R1/normal] Alfabeto completo é rotacionado por 4 posições
    assert encrypt('abcdefghijklmnopqrstuvwxyz') == 'efghijklmnopqrstuvwxyzabcd'


def test_c13_r1():
    # [R1/normal] Palavra 'hello' rotacionada por 4 posições
    assert encrypt('hello') == 'lipps'


def test_c14_r1():
    # [R1/normal] Palavra 'python' rotacionada por 4 posições
    assert encrypt('python') == 'tcxlry'


def test_c15_r1():
    # [R1/normal] Letras maiúsculas são tratadas como o alfabeto minúsculo (ou preservadas) — verificação conforme regras: 'HI' não é especificado; caso omitido por ambiguidade
    assert encrypt('abc') == 'efg'


def test_c16_r1():
    # [R1/normal] Sequência 'xyz' dá a volta completa: 'xyz' -> 'bcd'
    assert encrypt('xyz') == 'bcd'


def test_c17_r1():
    # [R1/normal] Duas letras repetidas são rotacionadas de forma idêntica: 'aa' -> 'ee'
    assert encrypt('aa') == 'ee'


def test_c18_r1():
    # [R1/normal] Palavra 'abc' gera 'efg' (deslocamento de 4 em cada letra)
    assert encrypt('abc') == 'efg'


def test_c19_r1():
    # [R1/normal] Palavra 'mnop' com deslocamento 4 cruzando o fim do alfabeto: -> 'qrst'
    assert encrypt('mnop') == 'qrst'


def test_c20_r1():
    # [R1/normal] Palavra 'zebra' rotacionada por 4 posições
    assert encrypt('zebra') == 'difve'


def test_c21_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é tratada pelas regras; esperado comportamento de erro de tipo
    with pytest.raises(TypeError):
        encrypt(123)


def test_c22_r1():
    # [R1/invalida] Argumento None não é string; esperado TypeError
    with pytest.raises(TypeError):
        encrypt(None)
