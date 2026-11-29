"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra de uma única letra permanece igual
    r = anti_shuffle('a')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c2_r1():
    # [R1/normal] Palavra com duas letras já ordenadas (ASCII crescente)
    r = anti_shuffle('Hi')
    assert type(r).__name__ == 'str'
    assert r == 'Hi'


def test_c3_r1():
    # [R1/normal] Palavra minúscula desordenada é reordenada pelo valor ASCII
    r = anti_shuffle('hello')
    assert type(r).__name__ == 'str'
    assert r == 'ehllo'


def test_c4_r1():
    # [R1/normal] Frase com palavras e pontuação: ordena dentro de cada palavra e preserva espaços e ordem das palavras
    r = anti_shuffle('Hello World!!!')
    assert type(r).__name__ == 'str'
    assert r == 'Hello !!!Wdlor'


def test_c5_r1():
    # [R1/normal] Maiúsculas têm ASCII menor que minúsculas: 'B' deve vir antes de 'a'
    r = anti_shuffle('ba')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c6_r1():
    # [R1/normal] Dígitos têm ASCII menor que letras e devem ser ordenados antes
    r = anti_shuffle('c3a1')
    assert type(r).__name__ == 'str'
    assert r == '13ac'


def test_c7_r1():
    # [R1/normal] Caracteres repetidos aparecem agrupados na ordem crescente
    r = anti_shuffle('banana')
    assert type(r).__name__ == 'str'
    assert r == 'aaabnn'


def test_c8_r1():
    # [R1/normal] Espaços múltiplos entre palavras são preservados
    r = anti_shuffle('ba  dc')
    assert type(r).__name__ == 'str'
    assert r == 'ab  cd'


def test_c9_r1():
    # [R1/normal] Espaço no início e no fim da string são preservados
    r = anti_shuffle(' cba ')
    assert type(r).__name__ == 'str'
    assert r == ' abc '


def test_c10_r1():
    # [R1/normal] Ordem das palavras é mantida mesmo quando a primeira está mais ordenada
    r = anti_shuffle('zy ab')
    assert type(r).__name__ == 'str'
    assert r == 'yz ab'


def test_c11_r1():
    # [R1/normal] Pontuação e símbolos especiais são ordenados pelo ASCII dentro da palavra
    r = anti_shuffle('!?a.')
    assert type(r).__name__ == 'str'
    assert r == '!.?a'


def test_c12_r1():
    # [R1/normal] Palavra já ordenada permanece inalterada (idempotência)
    r = anti_shuffle('abcd')
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c13_r1():
    # [R1/fronteira] String vazia retorna string vazia
    r = anti_shuffle('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Apenas espaços: nenhuma palavra, espaços preservados
    r = anti_shuffle('   ')
    assert type(r).__name__ == 'str'
    assert r == '   '


def test_c15_r1():
    # [R1/fronteira] Um único espaço entre duas palavras de uma letra
    r = anti_shuffle('b a')
    assert type(r).__name__ == 'str'
    assert r == 'b a'


def test_c16_r1():
    # [R1/fronteira] Caractere de maior ASCII comum (~) versus menor (espaço) dentro de uma palavra
    r = anti_shuffle('~ ~ ')
    assert type(r).__name__ == 'str'
    assert r == '~ ~ '


def test_c17_r1():
    # [R1/fronteira] Letra 'A' (65) versus 'a' (97): limite entre maiúsculas e minúsculas
    r = anti_shuffle('aA')
    assert type(r).__name__ == 'str'
    assert r == 'Aa'


def test_c18_r1():
    # [R1/fronteira] Dígito '0' (48) versus '9' (57): limite entre dígitos
    r = anti_shuffle('90')
    assert type(r).__name__ == 'str'
    assert r == '09'


def test_c19_r1():
    # [R1/normal] Quebra de linha tratada como caractere comum dentro da palavra, ordenado pelo ASCII
    r = anti_shuffle('b\na')
    assert type(r).__name__ == 'str'
    assert r == '\nab'


def test_c20_r1():
    # [R1/normal] Caracteres acentuados/Unicode ordenados pelo valor de código
    r = anti_shuffle('éa')
    assert type(r).__name__ == 'str'
    assert r == 'aé'


def test_c21_r1():
    # [R1/normal] Frase com várias palavras e pontuação intercalada
    r = anti_shuffle('dcba, gfe. zyx')
    assert type(r).__name__ == 'str'
    assert r == ',abcd .efg xyz'
