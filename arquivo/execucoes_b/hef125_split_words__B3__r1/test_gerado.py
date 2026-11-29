"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Texto com espaços: divide em palavras pelo espaço (exemplo da docstring)
    r = split_words('Hello world!')
    assert type(r).__name__ == 'list'
    assert r == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Texto com vírgulas e sem espaços: divide pela vírgula (exemplo da docstring)
    r = split_words('Hello,world!')
    assert type(r).__name__ == 'list'
    assert r == ['Hello', 'world!']


def test_c3_r1():
    # [R1/normal] Sem espaços nem vírgulas, letras minúsculas: conta letras de ordem ímpar (exemplo abcdef -> 3)
    r = split_words('abcdef')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Várias palavras separadas por espaços
    r = split_words('um dois tres')
    assert type(r).__name__ == 'list'
    assert r == ['um', 'dois', 'tres']


def test_c5_r1():
    # [R1/normal] Várias palavras separadas por vírgulas, sem espaços
    r = split_words('alfa,beta,gama')
    assert type(r).__name__ == 'list'
    assert r == ['alfa', 'beta', 'gama']


def test_c6_r1():
    # [R1/normal] Espaço tem prioridade sobre vírgula quando ambos existem
    r = split_words('a,b c,d')
    assert type(r).__name__ == 'list'
    assert r == ['a,b', 'c,d']


def test_c7_r1():
    # [R1/normal] Pontuação e caracteres especiais sem espaço nem vírgula: contagem de letras
    r = split_words('abc!def')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Somente a letra 'b' (ordem 1, ímpar)
    r = split_words('b')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] Somente a letra 'a' (ordem 0, par): nenhuma letra ímpar
    r = split_words('a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Letra 'z' (ordem 25, ímpar, valor máximo do alfabeto)
    r = split_words('z')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/normal] Palavra com todas as letras de ordem par (a, c, e): contagem zero
    r = split_words('ace')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Texto com espaço no início e no fim: divisão por espaços gerando possíveis strings vazias ou aparadas
    r = split_words(' a b ')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c13_r1():
    # [R1/fronteira] Vírgula no início e no fim, sem espaços
    r = split_words(',abc,')
    assert type(r).__name__ == 'list'
    assert r == ['', 'abc', '']


def test_c14_r1():
    # [R1/fronteira] Espaços consecutivos entre palavras
    r = split_words('ola  mundo')
    assert type(r).__name__ == 'list'
    assert r == ['ola', 'mundo']


def test_c15_r1():
    # [R1/fronteira] Vírgulas consecutivas, sem espaços
    r = split_words('x,,y')
    assert type(r).__name__ == 'list'
    assert r == ['x', '', 'y']


def test_c16_r1():
    # [R1/fronteira] Tabulação como separador de espaço em branco
    r = split_words('ola\tmundo')
    assert type(r).__name__ == 'list'
    assert r == ['ola', 'mundo']


def test_c17_r1():
    # [R1/fronteira] Letras maiúsculas não entram na contagem quando não há separadores
    r = split_words('ABCDEF')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/fronteira] Mistura de maiúsculas e minúsculas sem separadores: só minúsculas contam
    r = split_words('aBcDeF')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] Alfabeto completo minúsculo: 13 letras de ordem ímpar (b, d, f, ..., z)
    r = split_words('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c20_r1():
    # [R1/fronteira] Somente dígitos e símbolos, sem espaço nem vírgula: nenhuma letra minúscula
    r = split_words('123!@#')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/fronteira] String vazia: sem espaços nem vírgulas, nenhuma letra
    r = split_words('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/fronteira] Apenas um espaço: separador presente mas sem palavras
    r = split_words(' ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c23_r1():
    # [R1/fronteira] Apenas uma vírgula
    r = split_words(',')
    assert type(r).__name__ == 'list'
    assert r == ['', '']
