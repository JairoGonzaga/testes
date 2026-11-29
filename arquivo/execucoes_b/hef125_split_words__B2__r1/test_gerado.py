"""Testes gerados pela condição B2 (agente v2) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Texto com espaço separa palavras por whitespace, mantendo pontuação
    assert split_words('Hello world!') == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Vírgula sem espaço não é separador quando há whitespace; split por whitespace usado
    assert split_words('Hello,world! again') == ['Hello,world!', 'again']


def test_c3_r1():
    # [R1/normal] Sem whitespace, separa por vírgula
    assert split_words('Hello,world!') == ['Hello', 'world!']


def test_c4_r1():
    # [R1/normal] Sem whitespace, várias vírgulas geram várias partes
    assert split_words('a,b,c,d') == ['a', 'b', 'c', 'd']


def test_c5_r1():
    # [R1/normal] Múltiplos espaços consecutivos são tratados como um único separador
    assert split_words('one   two\tthree') == ['one', 'two', 'three']


def test_c6_r1():
    # [R1/normal] Tabulação e quebra de linha contam como whitespace
    assert split_words('alpha\tbeta\ngamma') == ['alpha', 'beta', 'gamma']


def test_c7_r1():
    # [R1/normal] Whitespace tem prioridade sobre vírgula quando ambos existem
    assert split_words('a,b c,d') == ['a,b', 'c,d']


def test_c8_r1():
    # [R1/normal] Sem whitespace nem vírgula, abcdef: letras minúsculas de ordem ímpar (b, d, f) = 3
    assert split_words('abcdef') == 3


def test_c9_r1():
    # [R1/normal] Contagem de letras de ordem ímpar: 'abc' -> apenas 'b' (1)
    assert split_words('abc') == 1


def test_c10_r1():
    # [R1/normal] Contagem para o alfabeto completo: ímpares em ord-'a' são 13 letras
    assert split_words('abcdefghijklmnopqrstuvwxyz') == 13


def test_c11_r1():
    # [R1/normal] Letra 'a' (ord 0, par) não conta; apenas 'a' sozinho resulta em 0
    assert split_words('a') == 0


def test_c12_r1():
    # [R1/normal] Letra 'z' (ord 25, ímpar) conta como 1
    assert split_words('z') == 1


def test_c13_r1():
    # [R1/normal] Letra 'b' (ord 1, ímpar) conta como 1
    assert split_words('b') == 1


def test_c14_r1():
    # [R1/normal] Maiúsculas não são contadas como letras minúsculas
    assert split_words('ABCDEF') == 0


def test_c15_r1():
    # [R1/normal] Apenas letras minúsculas de ordem ímpar são contadas em texto misto (sem espaço/vírgula)
    assert split_words('aBcDeF!') == 0


def test_c16_r1():
    # [R1/normal] Dígitos e símbolos não contam na contagem de letras
    assert split_words('1b2d3f') == 3


def test_c17_r1():
    # [R1/fronteira] Vírgula no início: split por vírgula gera string vazia como primeiro elemento
    assert split_words(',abc') == ['', 'abc']


def test_c18_r1():
    # [R1/fronteira] Espaço no início e no fim gera apenas as palavras, sem vazios
    assert split_words('  hi there  ') == ['hi', 'there']


def test_c19_r1():
    # [R1/fronteira] Única palavra sem separadores retorna lista com um elemento
    assert split_words('Hello!') == ['Hello!']


def test_c20_r1():
    # [R1/fronteira] Única letra minúscula de ordem ímpar sem separadores = 1
    assert split_words('h') == 0


def test_c21_r1():
    # [R1/fronteira] Vírgula isolada sem whitespace resulta em duas strings vazias
    assert split_words(',') == ['', '']


def test_c22_r1():
    # [R1/invalida] Entrada vazia sem whitespace nem vírgula: contagem de letras é 0
    assert split_words('') == 0


def test_c23_r1():
    # [R1/invalida] Tipo não-string como entrada deve gerar erro
    with pytest.raises(TypeError):
        split_words(123)
