"""Testes gerados pela condição B2 (agente v2) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/normal] Lista vazia deve resultar em string vazia (exemplo da docstring)
    assert concatenate([]) == ''


def test_c2_r1():
    # [R1/normal] Concatenação de três caracteres simples (exemplo da docstring)
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_c3_r1():
    # [R1/normal] Lista com um único elemento deve retornar esse próprio elemento
    assert concatenate(['xyz']) == 'xyz'


def test_c4_r1():
    # [R1/normal] Concatenação de palavras na ordem da lista
    assert concatenate(['hello', ' ', 'world']) == 'hello world'


def test_c5_r1():
    # [R1/normal] A ordem dos elementos deve ser preservada (não ordenar)
    assert concatenate(['c', 'a', 'b']) == 'cab'


def test_c6_r1():
    # [R1/normal] Strings repetidas devem ser concatenadas todas
    assert concatenate(['ab', 'ab', 'ab']) == 'ababab'


def test_c7_r1():
    # [R1/normal] Elementos de comprimentos diferentes são concatenados sem separador
    assert concatenate(['a', 'bcd', 'ef']) == 'abcdef'


def test_c8_r1():
    # [R1/normal] Strings vazias dentro da lista não alteram o resultado
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_c9_r1():
    # [R1/normal] Lista composta apenas de strings vazias resulta em string vazia
    assert concatenate(['', '', '']) == ''


def test_c10_r1():
    # [R1/normal] Espaços em branco são preservados na concatenação
    assert concatenate([' ', ' a ', 'b ']) == '  a b '


def test_c11_r1():
    # [R1/normal] Caracteres especiais e quebras de linha são preservados
    assert concatenate(['a\n', '\tb', '!@#']) == 'a\n\tb!@#'


def test_c12_r1():
    # [R1/normal] Caracteres Unicode (acentos e emojis) são concatenados corretamente
    assert concatenate(['São ', 'Paulo', ' 🚀']) == 'São Paulo 🚀'


def test_c13_r1():
    # [R1/normal] Lista com muitos elementos de um caractere produz string do mesmo tamanho
    assert concatenate(['x']) == 'x'


def test_c14_r1():
    # [R1/fronteira] Limite inferior: lista com zero elementos
    assert concatenate([]) == ''


def test_c15_r1():
    # [R1/fronteira] Limite inferior: lista com exatamente um elemento vazio
    assert concatenate(['']) == ''


def test_c16_r1():
    # [R1/fronteira] Limite: lista com dois elementos é o menor caso de concatenação real
    assert concatenate(['a', 'b']) == 'ab'


def test_c17_r1():
    # [R1/fronteira] Limite: um elemento não vazio seguido de vazio retorna apenas o primeiro
    assert concatenate(['a', '']) == 'a'


def test_c18_r1():
    # [R1/fronteira] Limite: string vazia seguida de elemento não vazio retorna apenas o segundo
    assert concatenate(['', 'a']) == 'a'


def test_c19_r1():
    # [R1/fronteira] Lista grande de elementos unitários concatenados na ordem
    assert concatenate(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']) == '0123456789'


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) não é coberta pelas regras de sucesso; deve levantar TypeError ao tentar iterar
    with pytest.raises(TypeError):
        concatenate(123)
