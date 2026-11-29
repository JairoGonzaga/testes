"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: texto separado por espaço em branco
    r = split_words('Hello world!')
    assert type(r).__name__ == 'list'
    assert r == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: sem espaço, separado por vírgula
    r = split_words('Hello,world!')
    assert type(r).__name__ == 'list'
    assert r == ['Hello', 'world!']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: sem espaço nem vírgula, contagem de letras minúsculas de ordem ímpar
    r = split_words('abcdef')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Várias palavras separadas por espaços simples
    r = split_words('um dois tres')
    assert type(r).__name__ == 'list'
    assert r == ['um', 'dois', 'tres']


def test_c5_r1():
    # [R1/normal] Vários espaços consecutivos entre palavras
    r = split_words('alpha   beta')
    assert type(r).__name__ == 'list'
    assert r == ['alpha', 'beta']


def test_c6_r1():
    # [R1/normal] Tabulação como espaço em branco separando palavras
    r = split_words('one\ttwo')
    assert type(r).__name__ == 'list'
    assert r == ['one', 'two']


def test_c7_r1():
    # [R1/normal] Quebra de linha como espaço em branco separando palavras
    r = split_words('one\ntwo')
    assert type(r).__name__ == 'list'
    assert r == ['one', 'two']


def test_c8_r1():
    # [R1/normal] Vírgulas múltiplas sem espaço em branco
    r = split_words('a,b,c,d')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c', 'd']


def test_c9_r1():
    # [R1/normal] Espaço em branco presente junto de vírgulas: prevalece o espaço
    r = split_words('x,y z')
    assert type(r).__name__ == 'list'
    assert r == ['x,y', 'z']


def test_c10_r1():
    # [R1/normal] Palavra única sem separadores, contagem de letras de ordem ímpar
    r = split_words('a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Alfabeto completo sem separadores: contagem de letras de ordem ímpar
    r = split_words('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c12_r1():
    # [R1/normal] Letras minúsculas repetidas sem separadores
    r = split_words('bbb')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c13_r1():
    # [R1/fronteira] Letra 'a' (ordem 0, par) sozinha sem separadores
    r = split_words('aa')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Letra 'z' (ordem 25, ímpar) como limite superior do alfabeto
    r = split_words('z')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Espaço em branco no início e no fim da string
    r = split_words(' hello world ')
    assert type(r).__name__ == 'list'
    assert r == ['hello', 'world']


def test_c16_r1():
    # [R1/fronteira] Vírgula no início e no fim, sem espaço em branco
    r = split_words(',ab,')
    assert type(r).__name__ == 'list'
    assert r == ['', 'ab', '']


def test_c17_r1():
    # [R1/fronteira] Única vírgula separando duas palavras
    r = split_words('a,b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c18_r1():
    # [R1/fronteira] Espaço em branco único separando duas palavras
    r = split_words('a b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c19_r1():
    # [R1/fronteira] String vazia: sem espaço em branco nem vírgula, contagem de letras é zero
    r = split_words('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/fronteira] Apenas espaços em branco, sem palavras
    r = split_words('   ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/invalida] Letras maiúsculas não entram na contagem de letras de ordem ímpar
    r = split_words('ABCDEF')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/invalida] Dígitos e símbolos sem espaço ou vírgula não são letras minúsculas
    r = split_words('12#$%')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/invalida] Mistura de minúsculas e maiúsculas sem separadores: só minúsculas contam
    r = split_words('aBcDeF')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c24_r1():
    # [R1/invalida] Caracteres não ASCII sem separadores: não são letras minúsculas do alfabeto
    r = split_words('çãé')
    assert type(r).__name__ == 'int'
    assert r == 0
