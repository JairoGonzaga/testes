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
    # [R1/normal] string simples com vogais minúsculas no meio e nas bordas
    r = remove_vowels('abcdef')
    assert type(r).__name__ == 'str'
    assert r == 'bcdf'


def test_c3_r1():
    # [R1/normal] string composta apenas por vogais minúsculas resulta em vazio
    r = remove_vowels('aaaaa')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] mistura de maiúsculas e minúsculas: vogais de ambos os casos removidas, consoante maiúscula mantida
    r = remove_vowels('aaBAA')
    assert type(r).__name__ == 'str'
    assert r == 'B'


def test_c5_r1():
    # [R1/normal] string sem nenhuma vogal permanece inalterada
    r = remove_vowels('zbcd')
    assert type(r).__name__ == 'str'
    assert r == 'zbcd'


def test_c6_r1():
    # [R1/normal] quebra de linha é preservada e vogais dos dois lados são removidas
    r = remove_vowels('abcdef\nghijklm')
    assert type(r).__name__ == 'str'
    assert r == 'bcdf\nghjklm'


def test_c7_r1():
    # [R1/normal] uma única vogal minúscula resulta em string vazia
    r = remove_vowels('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c8_r1():
    # [R1/normal] uma única consoante permanece
    r = remove_vowels('b')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c9_r1():
    # [R1/normal] uma única vogal maiúscula resulta em string vazia
    r = remove_vowels('A')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c10_r1():
    # [R1/normal] todas as cinco vogais minúsculas juntas são removidas
    r = remove_vowels('aeiou')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c11_r1():
    # [R1/normal] todas as cinco vogais maiúsculas juntas são removidas
    r = remove_vowels('AEIOU')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/normal] vogais intercaladas com consoantes em ordem mista de caixa
    r = remove_vowels('HeLLo')
    assert type(r).__name__ == 'str'
    assert r == 'HLL'


def test_c13_r1():
    # [R1/normal] espaços e pontuação são preservados ao remover vogais
    r = remove_vowels('ola, mundo!')
    assert type(r).__name__ == 'str'
    assert r == 'l, mnd!'


def test_c14_r1():
    # [R1/normal] dígitos e símbolos sem vogais permanecem inalterados
    r = remove_vowels('123-456')
    assert type(r).__name__ == 'str'
    assert r == '123-456'


def test_c15_r1():
    # [R1/normal] múltiplas quebras de linha com vogais em várias linhas
    r = remove_vowels('ab\nci\ndu')
    assert type(r).__name__ == 'str'
    assert r == 'b\nc\nd'


def test_c16_r1():
    # [R1/fronteira] string de tamanho dois composta por vogal seguida de consoante
    r = remove_vowels('ab')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c17_r1():
    # [R1/fronteira] string de tamanho dois composta por consoante seguida de vogal
    r = remove_vowels('ba')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c18_r1():
    # [R1/fronteira] vogal 'y' não é tratada como vogal e permanece
    r = remove_vowels('yy')
    assert type(r).__name__ == 'str'
    assert r == 'yy'


def test_c19_r1():
    # [R1/fronteira] caractere de espaço isolado permanece
    r = remove_vowels(' ')
    assert type(r).__name__ == 'str'
    assert r == ' '


def test_c20_r1():
    # [R1/normal] vogais acentuadas não são listadas entre as vogais e permanecem
    r = remove_vowels('á')
    assert type(r).__name__ == 'str'
    assert r == 'á'


def test_c21_r1():
    # [R1/normal] palavra comum com vogais em posições variadas
    r = remove_vowels('Python')
    assert type(r).__name__ == 'str'
    assert r == 'Pythn'
