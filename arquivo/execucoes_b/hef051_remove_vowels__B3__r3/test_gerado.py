"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef051_remove_vowels."""

import math

import pytest

from alvo import remove_vowels


def test_c1_r1():
    # [R1/normal] string vazia retorna string vazia
    r = remove_vowels('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c2_r1():
    # [R1/normal] string simples com vogais minúsculas no meio e nas extremidades
    r = remove_vowels('abcdef')
    assert type(r).__name__ == 'str'
    assert r == 'bcdf'


def test_c3_r1():
    # [R1/normal] string com quebra de linha: vogais removidas e newline preservado
    r = remove_vowels('abcdef\nghijklm')
    assert type(r).__name__ == 'str'
    assert r == 'bcdf\nghjklm'


def test_c4_r1():
    # [R1/normal] somente vogais minúsculas resulta em string vazia
    r = remove_vowels('aaaaa')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c5_r1():
    # [R1/normal] mistura de vogais minúsculas e maiúsculas com consoante maiúscula
    r = remove_vowels('aaBAA')
    assert type(r).__name__ == 'str'
    assert r == 'B'


def test_c6_r1():
    # [R1/normal] string sem nenhuma vogal permanece inalterada
    r = remove_vowels('zbcd')
    assert type(r).__name__ == 'str'
    assert r == 'zbcd'


def test_c7_r1():
    # [R1/normal] uma única vogal minúscula resulta em string vazia
    r = remove_vowels('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c8_r1():
    # [R1/normal] uma única consoante permanece inalterada
    r = remove_vowels('b')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c9_r1():
    # [R1/normal] todas as vogais minúsculas (a, e, i, o, u) são removidas
    r = remove_vowels('aeiou')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c10_r1():
    # [R1/normal] todas as vogais maiúsculas (A, E, I, O, U) são removidas
    r = remove_vowels('AEIOU')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c11_r1():
    # [R1/normal] vogais maiúsculas e minúsculas intercaladas com consoantes
    r = remove_vowels('HeLLo')
    assert type(r).__name__ == 'str'
    assert r == 'HLL'


def test_c12_r1():
    # [R1/normal] string com espaços: espaços e consoantes preservados, vogais removidas
    r = remove_vowels('a b c')
    assert type(r).__name__ == 'str'
    assert r == ' b c'


def test_c13_r1():
    # [R1/normal] string com dígitos e pontuação: não são vogais e devem ser preservados
    r = remove_vowels('a1,b2!')
    assert type(r).__name__ == 'str'
    assert r == '1,b2!'


def test_c14_r1():
    # [R1/normal] string com múltiplas quebras de linha e vogais em cada linha
    r = remove_vowels('ab\ncd\nef')
    assert type(r).__name__ == 'str'
    assert r == 'b\ncd\nf'


def test_c15_r1():
    # [R1/normal] vogais consecutivas no início e no fim da string são removidas
    r = remove_vowels('aeBcdiou')
    assert type(r).__name__ == 'str'
    assert r == 'Bcd'


def test_c16_r1():
    # [R1/fronteira] letra 'y' não é vogal segundo a especificação e deve ser preservada
    r = remove_vowels('yyy')
    assert type(r).__name__ == 'str'
    assert r == 'yyy'


def test_c17_r1():
    # [R1/fronteira] letras logo antes e depois das vogais (fronteira do alfabeto de vogais): 'b' e 'v' preservados, 'a' e 'u' removidos
    r = remove_vowels('bau')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c18_r1():
    # [R1/fronteira] letras vizinhas de 'e' e 'i' ('d','f','h','j') preservadas
    r = remove_vowels('dehfij')
    assert type(r).__name__ == 'str'
    assert r == 'dhfj'


def test_c19_r1():
    # [R1/fronteira] string de tamanho 2 com uma vogal e uma consoante
    r = remove_vowels('ax')
    assert type(r).__name__ == 'str'
    assert r == 'x'


def test_c20_r1():
    # [R1/fronteira] vogal maiúscula isolada resulta em string vazia
    r = remove_vowels('E')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c21_r1():
    # [R1/fronteira] consoante maiúscula isolada permanece inalterada
    r = remove_vowels('Z')
    assert type(r).__name__ == 'str'
    assert r == 'Z'
