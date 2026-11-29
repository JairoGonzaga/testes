"""Testes gerados pela condição B2 (agente v2) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra única de duas letras já em ordem ascendente ASCII permanece igual
    assert anti_shuffle('Hi') == 'Hi'


def test_c2_r1():
    # [R1/normal] Palavra minúscula é reordenada em ordem ascendente ASCII
    assert anti_shuffle('hello') == 'ehllo'


def test_c3_r1():
    # [R1/normal] Cada palavra é ordenada independentemente e pontuação faz parte da palavra; espaços e ordem das palavras são mantidos
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_c4_r1():
    # [R1/normal] Ordenação por valor ASCII coloca maiúsculas antes de minúsculas
    assert anti_shuffle('bA') == 'Ab'


def test_c5_r1():
    # [R1/normal] Palavra com caracteres repetidos é ordenada mantendo as repetições
    assert anti_shuffle('banana') == 'aaabnn'


def test_c6_r1():
    # [R1/normal] Várias palavras são cada uma ordenada e a ordem entre elas é preservada
    assert anti_shuffle('zebra apple mango') == 'abeXr aelpp agmno'


def test_c7_r1():
    # [R1/normal] Dígitos são ordenados por valor ASCII junto com letras
    assert anti_shuffle('b2a1') == '12ab'


def test_c8_r1():
    # [R1/normal] Palavra composta apenas de caracteres já ordenados não muda
    assert anti_shuffle('abc') == 'abc'


def test_c9_r1():
    # [R1/normal] Palavra em ordem decrescente é invertida para ordem ascendente
    assert anti_shuffle('cba') == 'abc'


def test_c10_r1():
    # [R1/normal] Espaços múltiplos entre palavras são preservados exatamente
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_c11_r1():
    # [R1/normal] Espaço à esquerda e à direita são preservados
    assert anti_shuffle(' ba ') == ' ab '


def test_c12_r1():
    # [R1/normal] Caracteres não alfabéticos como pontuação são ordenados por ASCII dentro da palavra
    assert anti_shuffle('!a?') == '!?a'


def test_c13_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert anti_shuffle('') == ''


def test_c14_r1():
    # [R1/fronteira] String composta apenas de espaços é preservada inteiramente
    assert anti_shuffle('   ') == '   '


def test_c15_r1():
    # [R1/fronteira] Caractere único permanece igual
    assert anti_shuffle('z') == 'z'


def test_c16_r1():
    # [R1/fronteira] Apenas um espaço retorna apenas um espaço
    assert anti_shuffle(' ') == ' '


def test_c17_r1():
    # [R1/fronteira] Espaço isolado entre duas palavras de um caractere é preservado
    assert anti_shuffle('b a') == 'b a'


def test_c18_r1():
    # [R1/normal] Palavra com todos os caracteres idênticos permanece igual
    assert anti_shuffle('aaaa') == 'aaaa'


def test_c19_r1():
    # [R1/normal] Caracteres com acento (não-ASCII) são ordenados pelo valor de código Unicode/ordinal
    assert anti_shuffle('éa') == 'aé'


def test_c20_r1():
    # [R1/normal] Caracteres de controle como tabulação são ordenados por valor ASCII dentro da palavra
    assert anti_shuffle('c\tb') == '\tbc'


def test_c21_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é tratada pelas regras; deve levantar exceção de tipo
    with pytest.raises(TypeError):
        anti_shuffle(123)


def test_c22_r1():
    # [R1/invalida] Entrada None (ausência de valor) não é tratada pelas regras; deve levantar exceção de tipo
    with pytest.raises(TypeError):
        anti_shuffle(None)
