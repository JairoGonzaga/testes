"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Frase com espaços: divide em palavras pelo espaço (exemplo da docstring)
    r = split_words('Hello world!')
    assert type(r).__name__ == 'list'
    assert r == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Frase com vírgulas e sem espaços: divide pela vírgula (exemplo da docstring)
    r = split_words('Hello,world!')
    assert type(r).__name__ == 'list'
    assert r == ['Hello', 'world!']


def test_c3_r1():
    # [R1/normal] Sem espaços nem vírgulas, letras minúsculas: conta letras de ordem ímpar (exemplo da docstring)
    r = split_words('abcdef')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/normal] Múltiplos espaços consecutivos devem ser tratados como separador de espaço
    r = split_words('um dois  tres')
    assert type(r).__name__ == 'list'
    assert r == ['um', 'dois', 'tres']


def test_c5_r1():
    # [R1/normal] Várias vírgulas sem espaços: divide em cada vírgula
    r = split_words('a,b,c')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c6_r1():
    # [R1/normal] Espaço presente tem prioridade sobre vírgula quando ambos existem
    r = split_words('a,b c')
    assert type(r).__name__ == 'list'
    assert r == ['a,b', 'c']


def test_c7_r1():
    # [R1/normal] Uma única palavra sem espaço nem vírgula, só minúsculas, letras pares na ordem: 'b' tem ordem 1 (ímpar)
    r = split_words('b')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] Letra 'a' (ordem 0, par) não conta como ímpar: deve retornar 0
    r = split_words('a')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Letra 'z' (ordem 25, ímpar) é contada
    r = split_words('z')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/normal] Alfabeto inteiro minúsculo: 13 letras de ordem ímpar (b,d,f,...,z)
    r = split_words('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'int'
    assert r == 13


def test_c11_r1():
    # [R1/normal] Letras repetidas são contadas cada ocorrência (b,b,b tem 3 ímpares)
    r = split_words('bbb')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/normal] Letras maiúsculas não são minúsculas: não devem ser contadas no ramo de contagem
    r = split_words('ABC')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] String vazia: não há espaço nem vírgula, e não há letras minúsculas de ordem ímpar
    r = split_words('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Apenas um espaço: fronteira do separador de espaço
    r = split_words(' ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Apenas uma vírgula: fronteira do separador de vírgula
    r = split_words(',')
    assert type(r).__name__ == 'list'
    assert r == ['', '']


def test_c16_r1():
    # [R1/fronteira] Espaço no início da frase: pode gerar elemento vazio na divisão
    r = split_words(' abc')
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c17_r1():
    # [R1/fronteira] Vírgula no final da string sem espaços
    r = split_words('abc,')
    assert type(r).__name__ == 'list'
    assert r == ['abc', '']


def test_c18_r1():
    # [R1/fronteira] Caracteres não alfabéticos sem espaço/vírgula: só letras minúsculas ímpares contam
    r = split_words('a1b2c3')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/fronteira] Letra 'y' (ordem 24, par) junto de 'x' (23, ímpar): conta apenas a ímpar
    r = split_words('xy')
    assert type(r).__name__ == 'int'
    assert r == 1
