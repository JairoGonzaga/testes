"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra de uma letra permanece inalterada
    r = anti_shuffle('Hi')
    assert type(r).__name__ == 'str'
    assert r == 'Hi'


def test_c2_r1():
    # [R1/normal] Uma palavra minúscula tem seus caracteres ordenados por valor ASCII
    r = anti_shuffle('hello')
    assert type(r).__name__ == 'str'
    assert r == 'ehllo'


def test_c3_r1():
    # [R1/normal] Frase com palavras e pontuação: cada palavra é ordenada e espaços/ordem das palavras são preservados
    r = anti_shuffle('Hello World!!!')
    assert type(r).__name__ == 'str'
    assert r == 'Hello !!!Wdlor'


def test_c4_r1():
    # [R1/normal] Ordenação por ASCII: letras maiúsculas vêm antes das minúsculas
    r = anti_shuffle('bA')
    assert type(r).__name__ == 'str'
    assert r == 'Ab'


def test_c5_r1():
    # [R1/normal] Caracteres de pontuação são ordenados junto com as letras pelo valor ASCII
    r = anti_shuffle('!a!')
    assert type(r).__name__ == 'str'
    assert r == '!!a'


def test_c6_r1():
    # [R1/normal] Palavra já ordenada permanece igual
    r = anti_shuffle('abc')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c7_r1():
    # [R1/normal] Palavra em ordem inversa é totalmente reordenada
    r = anti_shuffle('cba')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c8_r1():
    # [R1/normal] Caracteres repetidos são agrupados em ordem ascendente
    r = anti_shuffle('banana')
    assert type(r).__name__ == 'str'
    assert r == 'aaabnn'


def test_c9_r1():
    # [R1/normal] Dígitos são ordenados pelo valor ASCII dentro da palavra
    r = anti_shuffle('a1b2')
    assert type(r).__name__ == 'str'
    assert r == '12ab'


def test_c10_r1():
    # [R1/normal] Múltiplos espaços entre palavras são preservados
    r = anti_shuffle('ba  dc')
    assert type(r).__name__ == 'str'
    assert r == 'ab  cd'


def test_c11_r1():
    # [R1/normal] Espaço no início e no fim da string são preservados
    r = anti_shuffle(' cba ')
    assert type(r).__name__ == 'str'
    assert r == ' abc '


def test_c12_r1():
    # [R1/normal] Ordem original das palavras é mantida mesmo quando as palavras são reordenadas internamente
    r = anti_shuffle('zy ab')
    assert type(r).__name__ == 'str'
    assert r == 'yz ab'


def test_c13_r1():
    # [R1/fronteira] String vazia: não há palavras, resultado deve ser vazio
    r = anti_shuffle('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Apenas um espaço: o espaço é preservado
    r = anti_shuffle(' ')
    assert type(r).__name__ == 'str'
    assert r == ' '


def test_c15_r1():
    # [R1/fronteira] Apenas espaços múltiplos são preservados sem alteração
    r = anti_shuffle('   ')
    assert type(r).__name__ == 'str'
    assert r == '   '


def test_c16_r1():
    # [R1/fronteira] Caractere único não é alterado
    r = anti_shuffle('x')
    assert type(r).__name__ == 'str'
    assert r == 'x'


def test_c17_r1():
    # [R1/fronteira] Dois caracteres fora de ordem: menor limite com reordenação
    r = anti_shuffle('ba')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c18_r1():
    # [R1/fronteira] Dois caracteres já em ordem ASCII: nenhuma mudança
    r = anti_shuffle('ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c19_r1():
    # [R1/fronteira] Palavra com caracteres idênticos: resultado idêntico
    r = anti_shuffle('aaa')
    assert type(r).__name__ == 'str'
    assert r == 'aaa'


def test_c20_r1():
    # [R1/fronteira] Espaço (ASCII 32) é menor que letras e dígitos, deve ir para o início da palavra
    r = anti_shuffle('a b')
    assert type(r).__name__ == 'str'
    assert r == 'a b'
