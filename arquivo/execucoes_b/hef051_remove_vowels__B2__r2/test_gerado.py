"""Testes gerados pela condição B2 (agente v2) para hef051_remove_vowels."""

import math

import pytest

from alvo import remove_vowels


def test_c1_r1():
    # [R1/normal] string vazia retorna string vazia
    assert remove_vowels('') == ''


def test_c2_r1():
    # [R1/normal] remove vogais minúsculas de 'abcdef' deixando consoantes na ordem original
    assert remove_vowels('abcdef') == 'bcdf'


def test_c3_r1():
    # [R1/normal] string composta apenas de vogais retorna vazio
    assert remove_vowels('aaaaa') == ''


def test_c4_r1():
    # [R1/normal] vogais maiúsculas e minúsculas são removidas, consoante maiúscula é mantida
    assert remove_vowels('aaBAA') == 'B'


def test_c5_r1():
    # [R1/normal] string sem vogais é retornada inalterada
    assert remove_vowels('zbcd') == 'zbcd'


def test_c6_r1():
    # [R1/normal] quebra de linha é preservada e vogais de ambas as linhas são removidas
    assert remove_vowels('abcdef\nghijklm') == 'bcdf\nghjklm'


def test_c7_r1():
    # [R1/normal] vogais minúsculas isoladas são todas removidas
    assert remove_vowels('aeiou') == ''


def test_c8_r1():
    # [R1/normal] vogais maiúsculas isoladas são todas removidas
    assert remove_vowels('AEIOU') == ''


def test_c9_r1():
    # [R1/normal] todas as cinco vogais minúsculas são removidas de uma palavra mista
    assert remove_vowels('educacao') == 'dctc'


def test_c10_r1():
    # [R1/normal] vogais maiúsculas são removidas de uma palavra com inicial maiúscula
    assert remove_vowels('Python') == 'Pythn'


def test_c11_r1():
    # [R1/normal] espaços e pontuação não-vogal são preservados
    assert remove_vowels('ola, mundo!') == 'l, mnd!'


def test_c12_r1():
    # [R1/normal] dígitos e símbolos não-vogais são preservados
    assert remove_vowels('a1b2!c3') == '1b2!c3'


def test_c13_r1():
    # [R1/normal] string com apenas consoantes maiúsculas e minúsculas permanece igual
    assert remove_vowels('BCDFGhjk') == 'BCDFGhjk'


def test_c14_r1():
    # [R1/normal] espaços em branco isolados são preservados
    assert remove_vowels('   ') == '   '


def test_c15_r1():
    # [R1/normal] múltiplas quebras de linha consecutivas são preservadas sem as vogais
    assert remove_vowels('a\n\ne\nb') == '\n\n\nb'


def test_c16_r1():
    # [R1/fronteira] string de um único caractere vogal minúsculo resulta em vazio
    assert remove_vowels('a') == ''


def test_c17_r1():
    # [R1/fronteira] string de um único caractere consoante é retornada inalterada
    assert remove_vowels('b') == 'b'


def test_c18_r1():
    # [R1/fronteira] string de um único caractere vogal maiúsculo resulta em vazio
    assert remove_vowels('E') == ''


def test_c19_r1():
    # [R1/fronteira] vogal no início e no fim da string são ambas removidas
    assert remove_vowels('aba') == 'b'


def test_c20_r1():
    # [R1/fronteira] letra próxima às vogais no alfabeto (y, z) não é removida
    assert remove_vowels('yz') == 'yz'


def test_c21_r1():
    # [R1/invalida] entrada que não é string (inteiro) deve levantar exceção de tipo
    with pytest.raises(TypeError):
        remove_vowels(123)


def test_c22_r1():
    # [R1/invalida] entrada None deve levantar exceção de tipo
    with pytest.raises(TypeError):
        remove_vowels(None)
