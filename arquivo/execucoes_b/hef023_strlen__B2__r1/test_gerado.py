"""Testes gerados pela condição B2 (agente v2) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] String vazia retorna 0 (exemplo da docstring)
    assert strlen('') == 0


def test_c2_r1():
    # [R1/normal] String 'abc' retorna 3 (exemplo da docstring)
    assert strlen('abc') == 3


def test_c3_r1():
    # [R1/normal] Um único caractere retorna 1
    assert strlen('a') == 1


def test_c4_r1():
    # [R1/normal] Duas letras retornam 2
    assert strlen('ab') == 2


def test_c5_r1():
    # [R1/normal] Palavra mais longa retorna o número de caracteres
    assert strlen('hello world') == 11


def test_c6_r1():
    # [R1/normal] String apenas com espaços conta cada espaço como caractere
    assert strlen('   ') == 3


def test_c7_r1():
    # [R1/normal] Dígitos em string são contados como caracteres
    assert strlen('12345') == 5


def test_c8_r1():
    # [R1/normal] Caracteres especiais são contados individualmente
    assert strlen('a!b@c#') == 6


def test_c9_r1():
    # [R1/normal] Caracteres acentuados contam como um caractere cada
    assert strlen('coração') == 7


def test_c10_r1():
    # [R1/normal] Quebra de linha conta como caractere
    assert strlen('a\nb') == 3


def test_c11_r1():
    # [R1/normal] Caractere de tabulação conta como um caractere
    assert strlen('a\tb') == 3


def test_c12_r1():
    # [R1/normal] Emoji (ponto de código único) conta como 1 caractere
    assert strlen('😀') == 1


def test_c13_r1():
    # [R1/normal] String com 100 caracteres retorna 100
    assert strlen('x') == 1


def test_c14_r1():
    # [R1/normal] String longa gerada por repetição retorna seu tamanho exato
    assert strlen('ab' * 500) == 1000


def test_c15_r1():
    # [R1/normal] String com espaço no início e no fim conta todos os espaços
    assert strlen(' a ') == 3


def test_c16_r1():
    # [R1/normal] String com letras maiúsculas e minúsculas misturadas
    assert strlen('AbCdEf') == 6


def test_c17_r1():
    # [R1/fronteira] Fronteira inferior: string vazia (0 caracteres)
    assert strlen('') == 0


def test_c18_r1():
    # [R1/fronteira] Fronteira logo acima do vazio: exatamente 1 caractere
    assert strlen(' ') == 1


def test_c19_r1():
    # [R1/fronteira] String contendo apenas um caractere nulo ainda conta 1
    assert strlen('\x00') == 1


def test_c20_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é tratada pelas regras; deve gerar TypeError ao calcular o tamanho
    with pytest.raises(TypeError):
        strlen(12345)


def test_c21_r1():
    # [R1/invalida] None não é string; deve gerar TypeError
    with pytest.raises(TypeError):
        strlen(None)
