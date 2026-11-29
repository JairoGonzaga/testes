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
    # [R1/normal] string simples com vogais minúsculas no meio e início
    r = remove_vowels('abcdef')
    assert type(r).__name__ == 'str'
    assert r == 'bcdf'


def test_c3_r1():
    # [R1/normal] string composta apenas por vogais minúsculas retorna vazio
    r = remove_vowels('aaaaa')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] mistura de vogais maiúsculas e minúsculas, consoante maiúscula preservada
    r = remove_vowels('aaBAA')
    assert type(r).__name__ == 'str'
    assert r == 'B'


def test_c5_r1():
    # [R1/normal] string sem vogais retorna a própria string
    r = remove_vowels('zbcd')
    assert type(r).__name__ == 'str'
    assert r == 'zbcd'


def test_c6_r1():
    # [R1/normal] quebra de linha é preservada enquanto vogais são removidas
    r = remove_vowels('abcdef\nghijklm')
    assert type(r).__name__ == 'str'
    assert r == 'bcdf\nghjklm'


def test_c7_r1():
    # [R1/normal] vogal única minúscula retorna vazio
    r = remove_vowels('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c8_r1():
    # [R1/normal] consoante única retorna ela mesma
    r = remove_vowels('b')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c9_r1():
    # [R1/normal] vogal única maiúscula retorna vazio
    r = remove_vowels('E')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c10_r1():
    # [R1/normal] todas as cinco vogais minúsculas juntas retornam vazio
    r = remove_vowels('aeiou')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c11_r1():
    # [R1/normal] todas as cinco vogais maiúsculas juntas retornam vazio
    r = remove_vowels('AEIOU')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/normal] vogais e consoantes alternadas
    r = remove_vowels('banana')
    assert type(r).__name__ == 'str'
    assert r == 'bnn'


def test_c13_r1():
    # [R1/normal] espaços e pontuação são preservados
    r = remove_vowels('a b, c!')
    assert type(r).__name__ == 'str'
    assert r == ' b, c!'


def test_c14_r1():
    # [R1/normal] consoantes maiúsculas e minúsculas sem vogais são preservadas
    r = remove_vowels('BCDfg')
    assert type(r).__name__ == 'str'
    assert r == 'BCDfg'


def test_c15_r1():
    # [R1/normal] múltiplas quebras de linha com vogais em cada linha
    r = remove_vowels('ab\ncd\nef')
    assert type(r).__name__ == 'str'
    assert r == 'b\ncd\nf'


def test_c16_r1():
    # [R1/fronteira] string com vogal apenas no início
    r = remove_vowels('ab')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c17_r1():
    # [R1/fronteira] string com vogal apenas no fim
    r = remove_vowels('ba')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c18_r1():
    # [R1/fronteira] vogais adjacentes no início e no fim
    r = remove_vowels('aba')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c19_r1():
    # [R1/fronteira] letra 'y' não é vogal segundo as regras e deve ser preservada
    r = remove_vowels('yyy')
    assert type(r).__name__ == 'str'
    assert r == 'yyy'


def test_c20_r1():
    # [R1/fronteira] quebra de linha isolada sem letras
    r = remove_vowels('\n')
    assert type(r).__name__ == 'str'
    assert r == '\n'


def test_c21_r1():
    # [R1/fronteira] string com somente espaço em branco é preservada
    r = remove_vowels(' ')
    assert type(r).__name__ == 'str'
    assert r == ' '
