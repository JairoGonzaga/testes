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
    # [R1/fronteira] String de um único caractere retorna 1 (menor tamanho não vazio)
    assert strlen('a') == 1


def test_c4_r1():
    # [R1/normal] String de dois caracteres retorna 2
    assert strlen('ab') == 2


def test_c5_r1():
    # [R1/normal] String com espaços conta cada espaço como caractere
    assert strlen('a b c') == 5


def test_c6_r1():
    # [R1/normal] String composta apenas por espaços conta cada espaço
    assert strlen('   ') == 3


def test_c7_r1():
    # [R1/normal] String com dígitos numéricos conta cada caractere
    assert strlen('12345') == 5


def test_c8_r1():
    # [R1/normal] String com caracteres especiais conta cada símbolo
    assert strlen('!@#$%') == 5


def test_c9_r1():
    # [R1/normal] String com letras maiúsculas e minúsculas
    assert strlen('AbCdEf') == 6


def test_c10_r1():
    # [R1/normal] String com quebra de linha conta o caractere de nova linha como um
    assert strlen('ab\ncd') == 5


def test_c11_r1():
    # [R1/normal] String com tabulação conta o caractere de tabulação como um
    assert strlen('a\tb') == 3


def test_c12_r1():
    # [R1/normal] String com acentos conta cada caractere Unicode como um
    assert strlen('coração') == 7


def test_c13_r1():
    # [R1/normal] String com emoji conta o emoji como um caractere
    assert strlen('a😀b') == 3


def test_c14_r1():
    # [R1/normal] String longa com 100 caracteres
    assert strlen('x' * 100) == 100


def test_c15_r1():
    # [R1/normal] String longa com 10000 caracteres
    assert strlen('ab' * 5000) == 10000


def test_c16_r1():
    # [R1/normal] String com caractere nulo conta como um caractere
    assert strlen('a\x00b') == 3


def test_c17_r1():
    # [R1/normal] String com aspas simples e duplas conta cada caractere
    assert strlen('"\'') == 2


def test_c18_r1():
    # [R1/normal] String com barra invertida seguida de letra conta os dois caracteres separadamente
    assert strlen('\\n') == 2


def test_c19_r1():
    # [R1/normal] String com espaço interno conta todos os caracteres incluindo o espaço
    assert strlen('hello world') == 11


def test_c20_r1():
    # [R1/invalida] Entrada None não é string e deve gerar TypeError ao calcular o tamanho
    with pytest.raises(TypeError):
        strlen(None)


def test_c21_r1():
    # [R1/invalida] Entrada inteira não é string e deve gerar TypeError
    with pytest.raises(TypeError):
        strlen(123)
