"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra de uma única letra permanece igual
    r = anti_shuffle('A')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c2_r1():
    # [R1/normal] Palavra de duas letras já em ordem ascii permanece igual
    r = anti_shuffle('Hi')
    assert type(r).__name__ == 'str'
    assert r == 'Hi'


def test_c3_r1():
    # [R1/normal] Palavra minúscula desordenada é reordenada por valor ascii
    r = anti_shuffle('hello')
    assert type(r).__name__ == 'str'
    assert r == 'ehllo'


def test_c4_r1():
    # [R1/normal] Frase com palavras e pontuação: cada palavra ordenada e espaços preservados
    r = anti_shuffle('Hello World!!!')
    assert type(r).__name__ == 'str'
    assert r == 'Hello !!!Wdlor'


def test_c5_r1():
    # [R1/normal] Duas palavras simples separadas por um espaço
    r = anti_shuffle('cba fed')
    assert type(r).__name__ == 'str'
    assert r == 'abc def'


def test_c6_r1():
    # [R1/normal] Ordenação ascii: letra maiúscula vem antes de minúscula
    r = anti_shuffle('bA')
    assert type(r).__name__ == 'str'
    assert r == 'Ab'


def test_c7_r1():
    # [R1/normal] Ordenação ascii considera dígitos antes de letras
    r = anti_shuffle('b2a1')
    assert type(r).__name__ == 'str'
    assert r == '12ab'


def test_c8_r1():
    # [R1/normal] Caracteres repetidos são mantidos e ordenados
    r = anti_shuffle('banana')
    assert type(r).__name__ == 'str'
    assert r == 'aaabnn'


def test_c9_r1():
    # [R1/normal] Vários espaços consecutivos entre palavras são preservados
    r = anti_shuffle('ba  dc')
    assert type(r).__name__ == 'str'
    assert r == 'ab  cd'


def test_c10_r1():
    # [R1/normal] Espaço no início da string é preservado
    r = anti_shuffle(' ba')
    assert type(r).__name__ == 'str'
    assert r == ' ab'


def test_c11_r1():
    # [R1/normal] Espaço no final da string é preservado
    r = anti_shuffle('ba ')
    assert type(r).__name__ == 'str'
    assert r == 'ab '


def test_c12_r1():
    # [R1/normal] Ordem das palavras na frase é mantida mesmo com ordenação interna
    r = anti_shuffle('zy ab')
    assert type(r).__name__ == 'str'
    assert r == 'yz ab'


def test_c13_r1():
    # [R1/fronteira] String vazia retorna string vazia
    r = anti_shuffle('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] String composta apenas de espaços permanece inalterada
    r = anti_shuffle('   ')
    assert type(r).__name__ == 'str'
    assert r == '   '


def test_c15_r1():
    # [R1/fronteira] Uma única palavra com caracteres já em ordem permanece igual
    r = anti_shuffle('abc')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c16_r1():
    # [R1/fronteira] Palavra de tamanho dois com caracteres invertidos é o menor caso de reordenação
    r = anti_shuffle('ba')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c17_r1():
    # [R1/fronteira] Palavra com caracteres idênticos permanece igual
    r = anti_shuffle('aaa')
    assert type(r).__name__ == 'str'
    assert r == 'aaa'


def test_c18_r1():
    # [R1/normal] Pontuação dentro de palavra é ordenada junto com as letras
    r = anti_shuffle('a.b')
    assert type(r).__name__ == 'str'
    assert r == '.ab'


def test_c19_r1():
    # [R1/normal] Tabulação/quebra não são separadores, apenas espaço; caracteres mantidos
    r = anti_shuffle('ba dc fe')
    assert type(r).__name__ == 'str'
    assert r == 'ab cd ef'
