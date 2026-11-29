"""Testes gerados pela condição B (agente) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Texto com espaços em branco é dividido em palavras pelo espaço, mantendo pontuação dentro da palavra
    assert split_words('Hello world!') == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Sem espaços, mas com vírgulas, divide-se pelas vírgulas
    assert split_words('Hello,world!') == ['Hello', 'world!']


def test_c3_r1():
    # [R1/normal] Sem espaços nem vírgulas, retorna a quantidade de letras minúsculas de ordem ímpar (a=0, b=1, ...). Em 'abcdef' são b, d, f, totalizando 3
    assert split_words('abcdef') == 3


def test_c4_r1():
    # [R1/normal] Quando há espaços, a prioridade é o espaço: a vírgula não causa divisão se existir espaço no texto
    assert split_words('Hello, world') == ['Hello,', 'world']


def test_c5_r1():
    # [R1/normal] Múltiplas vírgulas sem espaços dividem em várias palavras
    assert split_words('a,b,c') == ['a', 'b', 'c']


def test_c6_r1():
    # [R1/normal] Múltiplos espaços consecutivos com divisão pelo espaço em branco
    assert split_words('one two three') == ['one', 'two', 'three']


def test_c7_r1():
    # [R1/fronteira] String vazia não possui espaços nem vírgulas, então conta letras minúsculas de ordem ímpar: zero
    assert split_words('') == 0


def test_c8_r1():
    # [R1/fronteira] Única letra 'a' (ordem 0, par) não conta, resultado zero
    assert split_words('a') == 0


def test_c9_r1():
    # [R1/fronteira] Única letra 'b' (ordem 1, ímpar) conta, resultado um
    assert split_words('b') == 1


def test_c10_r1():
    # [R1/fronteira] Alfabeto completo: letras de ordem ímpar são b, d, f, ..., z, totalizando 13
    assert split_words('abcdefghijklmnopqrstuvwxyz') == 13


def test_c11_r1():
    # [R1/fronteira] Somente um espaço no texto resulta em duas palavras vazias nas extremidades
    assert split_words(' ') == ['', '']


def test_c12_r1():
    # [R1/fronteira] Somente uma vírgula divide em duas strings vazias
    assert split_words(',') == ['', '']


def test_c13_r1():
    # [R1/fronteira] Sem espaços nem vírgulas, letras maiúsculas não são contadas; apenas minúsculas de ordem ímpar
    assert split_words('ABCDEF') == 0


def test_c14_r1():
    # [R1/normal] Sem espaços nem vírgulas, caracteres não alfabéticos não contam; apenas letras minúsculas de ordem ímpar
    assert split_words('a1b2c3d!') == 2
