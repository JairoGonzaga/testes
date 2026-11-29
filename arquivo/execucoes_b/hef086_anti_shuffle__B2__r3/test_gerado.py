"""Testes gerados pela condição B2 (agente v2) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] palavra de duas letras já em ordem ascendente permanece igual
    assert anti_shuffle('Hi') == 'Hi'


def test_c2_r1():
    # [R1/normal] palavra minúscula é reordenada pelos valores ASCII dos caracteres
    assert anti_shuffle('hello') == 'ehllo'


def test_c3_r1():
    # [R1/normal] pontuação e maiúsculas: cada palavra é ordenada individualmente e a pontuação faz parte da palavra
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_c4_r1():
    # [R1/normal] maiúsculas têm ASCII menor que minúsculas, logo vêm antes na ordenação
    assert anti_shuffle('bA') == 'Ab'


def test_c5_r1():
    # [R1/normal] palavra já ordenada não se altera
    assert anti_shuffle('abc') == 'abc'


def test_c6_r1():
    # [R1/normal] palavra em ordem inversa é totalmente ordenada
    assert anti_shuffle('zyx') == 'xyz'


def test_c7_r1():
    # [R1/normal] caracteres repetidos são preservados e ordenados
    assert anti_shuffle('banana') == 'aaabnn'


def test_c8_r1():
    # [R1/normal] dígitos são ordenados por valor ASCII (dígitos vêm antes de letras)
    assert anti_shuffle('a1b2') == '12ab'


def test_c9_r1():
    # [R1/normal] cada palavra é ordenada independentemente, sem misturar caracteres entre palavras
    assert anti_shuffle('dcba hgfe') == 'abcd efgh'


def test_c10_r1():
    # [R1/normal] palavras de tamanhos diferentes são todas ordenadas
    assert anti_shuffle('cat dog bird') == 'act dgo bdir'


def test_c11_r1():
    # [R1/normal] caracteres não alfabéticos como '@' e '#' são ordenados pelo ASCII junto com letras
    assert anti_shuffle('b@a#') == '#@ab'


def test_c12_r1():
    # [R1/normal] palavra com um único caractere permanece igual
    assert anti_shuffle('x') == 'x'


def test_c13_r1():
    # [R1/normal] palavra com caracteres idênticos permanece igual
    assert anti_shuffle('aaa') == 'aaa'


def test_c14_r1():
    # [R1/normal] palavras com maiúsculas e minúsculas misturadas são ordenadas pelo ASCII
    assert anti_shuffle('Zebra apple') == 'Zaberr aelpp'


def test_c15_r1():
    # [R1/normal] espaços simples preservam a posição das palavras na frase
    assert anti_shuffle('ba dc fe') == 'ab cd ef'


def test_c16_r1():
    # [R1/normal] ordem das palavras é mantida (não há reordenação entre palavras)
    assert anti_shuffle('world hello') == 'dlorw ehllo'


def test_c17_r1():
    # [R1/normal] espaços múltiplos entre palavras são preservados
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_c18_r1():
    # [R1/normal] espaços à esquerda e à direita são preservados
    assert anti_shuffle(' ba ') == ' ab '


def test_c19_r1():
    # [R1/normal] espaço isolado é mantido como está
    assert anti_shuffle(' ') == ' '


def test_c20_r1():
    # [R1/fronteira] string vazia retorna string vazia
    assert anti_shuffle('') == ''


def test_c21_r1():
    # [R1/normal] ordenação usa valor ASCII: espaço (32) vem antes de '!' (33), que vem antes de letras
    assert anti_shuffle('!a ') == 'a! '


def test_c22_r1():
    # [R1/normal] caracteres acentuados ou não-ASCII são ordenados por seu valor de código (ord)
    assert anti_shuffle('éa') == 'aé'
