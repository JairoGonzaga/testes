"""Testes gerados pela condição B (agente) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Texto com espaços em branco deve ser dividido por espaços (exemplo da docstring)
    assert split_words('Hello world!') == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Texto sem espaços, mas com vírgulas, deve ser dividido por vírgulas (exemplo da docstring)
    assert split_words('Hello,world!') == ['Hello', 'world!']


def test_c3_r1():
    # [R1/normal] Sem espaços nem vírgulas, deve retornar a contagem de letras minúsculas de ordem ímpar (a=0, b=1, ...). Para 'abcdef': a(0) b(1) c(2) d(3) e(4) f(5) -> ímpares b, d, f = 3
    assert split_words('abcdef') == 3


def test_c4_r1():
    # [R1/normal] Texto com múltiplos espaços consecutivos e espaços nas extremidades: a prioridade é o espaço em branco
    assert split_words('  um  dois ') == ['um', 'dois']


def test_c5_r1():
    # [R1/normal] Quando há espaço e vírgula, o espaço tem prioridade: divide por espaço e a vírgula permanece no item
    assert split_words('a,b c,d') == ['a,b', 'c,d']


def test_c6_r1():
    # [R1/normal] Sem espaços, com múltiplas vírgulas, divide em cada vírgula
    assert split_words('a,b,c') == ['a', 'b', 'c']


def test_c7_r1():
    # [R1/fronteira] String vazia: não há espaços nem vírgulas e não há letras minúsculas de ordem ímpar, logo a contagem é 0
    assert split_words('') == 0


def test_c8_r1():
    # [R1/fronteira] Apenas letras minúsculas de ordem par (a, c, e) sem espaços/vírgulas: contagem 0
    assert split_words('ace') == 0


def test_c9_r1():
    # [R1/fronteira] Letra 'z' (ordem 25, ímpar) isolada: contagem 1
    assert split_words('z') == 1


def test_c10_r1():
    # [R1/fronteira] Alfabeto completo de minúsculas: ordens ímpares são b, d, f, ..., z, total 13
    assert split_words('abcdefghijklmnopqrstuvwxyz') == 13


def test_c11_r1():
    # [R1/fronteira] Apenas um espaço: divide em duas strings vazias
    assert split_words(' ') == ['', '']
