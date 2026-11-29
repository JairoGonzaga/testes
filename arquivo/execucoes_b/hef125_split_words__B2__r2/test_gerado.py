"""Testes gerados pela condição B2 (agente v2) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Texto com espaço separa em palavras, mantendo pontuação
    assert split_words('Hello world!') == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Vírgula sem espaço não é separador quando há espaço no texto (espaço tem prioridade ao verificar o texto inteiro, mas aqui só há vírgula, logo separa por vírgula)
    assert split_words('Hello,world!') == ['Hello', 'world!']


def test_c3_r1():
    # [R1/normal] Vários espaços entre palavras produzem a lista de palavras
    assert split_words('one two three') == ['one', 'two', 'three']


def test_c4_r1():
    # [R1/normal] Vários separadores por vírgula
    assert split_words('a,b,c,d') == ['a', 'b', 'c', 'd']


def test_c5_r1():
    # [R1/normal] Com espaço presente, a vírgula não é separador: o texto inteiro com vírgula fica numa palavra só quando há espaço
    assert split_words('a,b c') == ['a,b', 'c']


def test_c6_r1():
    # [R1/normal] Palavra única sem espaço nem vírgula: contagem de letras minúsculas de ordem ímpar
    assert split_words('abcdef') == 3


def test_c7_r1():
    # [R1/normal] Apenas a letra 'a' (ordem 0, par) não conta como ímpar
    assert split_words('a') == 0


def test_c8_r1():
    # [R1/normal] Apenas a letra 'b' (ordem 1, ímpar) conta
    assert split_words('b') == 1


def test_c9_r1():
    # [R1/normal] Alfabeto completo: 13 letras de ordem ímpar (b,d,f,...,z)
    assert split_words('abcdefghijklmnopqrstuvwxyz') == 13


def test_c10_r1():
    # [R1/normal] Letra 'z' (ordem 25, ímpar) é contada
    assert split_words('z') == 1


def test_c11_r1():
    # [R1/normal] Letras maiúsculas não são contadas (apenas minúsculas)
    assert split_words('ABCDEF') == 0


def test_c12_r1():
    # [R1/normal] Somente minúsculas e maiúsculas misturadas: conta apenas as minúsculas de ordem ímpar
    assert split_words('aBcDeF') == 1


def test_c13_r1():
    # [R1/normal] Caracteres não alfabéticos não são contados quando não há espaço nem vírgula
    assert split_words('a1b2c3!') == 1


def test_c14_r1():
    # [R1/normal] Texto com espaço: o caso de contagem não se aplica, retorna lista
    assert split_words('abc def') == ['abc', 'def']


def test_c15_r1():
    # [R1/normal] Texto com vírgula e sem espaço, com palavras vazias entre vírgulas consecutivas
    assert split_words('a,,b') == ['a', '', 'b']


def test_c16_r1():
    # [R1/fronteira] String vazia sem espaço nem vírgula: contagem zero
    assert split_words('') == 0


def test_c17_r1():
    # [R1/fronteira] Somente um espaço: separa por espaço, gerando lista com palavras vazias
    assert split_words(' ') == ['', '']


def test_c18_r1():
    # [R1/fronteira] Somente uma vírgula (sem espaço): separa por vírgula gerando duas strings vazias
    assert split_words(',') == ['', '']


def test_c19_r1():
    # [R1/fronteira] Espaço no início e no fim do texto gera palavras vazias nas extremidades
    assert split_words(' a b ') == ['', 'a', 'b', '']


def test_c20_r1():
    # [R1/fronteira] Vírgula no início e no fim sem espaço
    assert split_words(',a,') == ['', 'a', '']


def test_c21_r1():
    # [R1/fronteira] Palavra única de uma letra de ordem ímpar, limite inferior do intervalo ímpar
    assert split_words('c') == 0


def test_c22_r1():
    # [R1/normal] Repetição de letra conta cada ocorrência
    assert split_words('bbb') == 3


def test_c23_r1():
    # [R1/invalida] Entrada None não é string válida
    with pytest.raises(TypeError):
        split_words(None)


def test_c24_r1():
    # [R1/invalida] Entrada numérica não é string
    with pytest.raises(TypeError):
        split_words(123)
