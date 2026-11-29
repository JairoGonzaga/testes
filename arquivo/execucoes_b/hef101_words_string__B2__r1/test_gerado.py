"""Testes gerados pela condição B2 (agente v2) para hef101_words_string."""

import math

import pytest

from alvo import words_string


def test_c1_r1():
    # [R1/normal] Palavras separadas por vírgula e espaço (exemplo da docstring)
    assert words_string('Hi, my name is John') == ['Hi', 'my', 'name', 'is', 'John']


def test_c2_r1():
    # [R1/normal] Seis palavras separadas por vírgula e espaço (exemplo da docstring)
    assert words_string('One, two, three, four, five, six') == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Palavras separadas apenas por espaços
    assert words_string('Hello world again') == ['Hello', 'world', 'again']


def test_c4_r1():
    # [R1/normal] Palavras separadas apenas por vírgulas (sem espaços)
    assert words_string('alpha,beta,gamma') == ['alpha', 'beta', 'gamma']


def test_c5_r1():
    # [R1/normal] Uma única palavra, sem separadores
    assert words_string('Hello') == ['Hello']


def test_c6_r1():
    # [R1/normal] Duas palavras separadas por um único espaço
    assert words_string('one two') == ['one', 'two']


def test_c7_r1():
    # [R1/normal] Duas palavras separadas por uma única vírgula
    assert words_string('one,two') == ['one', 'two']


def test_c8_r1():
    # [R1/normal] Vírgula seguida de espaço como separador misto com espaços simples
    assert words_string('a, b c, d') == ['a', 'b', 'c', 'd']


def test_c9_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas são preservadas
    assert words_string('Python, JAVA, rust') == ['Python', 'JAVA', 'rust']


def test_c10_r1():
    # [R1/normal] Palavras contendo dígitos são mantidas como estão
    assert words_string('abc1, 2def, x3y') == ['abc1', '2def', 'x3y']


def test_c11_r1():
    # [R1/normal] Palavras com hífen ou apóstrofo são mantidas inteiras (apenas vírgula e espaço separam)
    assert words_string("well-known, don't stop") == ['well-known', "don't", 'stop']


def test_c12_r1():
    # [R1/normal] Palavras com acentos são preservadas
    assert words_string('café, pão, açúcar') == ['café', 'pão', 'açúcar']


def test_c13_r1():
    # [R1/normal] Muitas palavras separadas por vírgula e espaço mantêm a ordem original
    assert words_string('z, y, x, w, v, u, t') == ['z', 'y', 'x', 'w', 'v', 'u', 't']


def test_c14_r1():
    # [R1/normal] Palavras repetidas são todas retornadas, na ordem em que aparecem
    assert words_string('go, go, stop, go') == ['go', 'go', 'stop', 'go']


def test_c15_r1():
    # [R1/normal] Palavra de um único caractere
    assert words_string('a') == ['a']


def test_c16_r1():
    # [R1/fronteira] Entrada composta somente por um separador de vírgula seguido de espaço, sem palavras (retorno vazio ou separadores descartados conforme regra de separação)
    assert words_string('') == []


def test_c17_r1():
    # [R1/fronteira] Entrada de tamanho mínimo: uma palavra de dois caracteres
    assert words_string('ab') == ['ab']


def test_c18_r1():
    # [R1/fronteira] Palavra única longa sem separadores é retornada inteira
    assert words_string('supercalifragilisticexpialidocious') == ['supercalifragilisticexpialidocious']


def test_c19_r1():
    # [R1/fronteira] Duas palavras separadas por vírgula e espaço, no limite mínimo de separação dupla
    assert words_string('x, y') == ['x', 'y']


def test_c20_r1():
    # [R1/fronteira] Palavras separadas por espaços múltiplos consecutivos não geram palavras vazias
    assert words_string('one  two   three') == ['one', 'two', 'three']


def test_c21_r1():
    # [R1/invalida] Entrada que não é string (inteiro) deve gerar erro
    with pytest.raises(AttributeError):
        words_string(123)


def test_c22_r1():
    # [R1/invalida] Entrada None deve gerar erro
    with pytest.raises(AttributeError):
        words_string(None)
