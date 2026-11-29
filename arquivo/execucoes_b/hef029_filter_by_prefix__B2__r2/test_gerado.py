"""Testes gerados pela condição B2 (agente v2) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] lista vazia retorna lista vazia
    assert filter_by_prefix([], 'a') == []


def test_c2_r1():
    # [R1/normal] exemplo da docstring: filtra strings que começam com 'a'
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] nenhuma string começa com o prefixo, retorna lista vazia
    assert filter_by_prefix(['bcd', 'cde'], 'a') == []


def test_c4_r1():
    # [R1/normal] todas as strings começam com o prefixo, todas são retornadas
    assert filter_by_prefix(['apple', 'ant', 'axe'], 'a') == ['apple', 'ant', 'axe']


def test_c5_r1():
    # [R1/normal] a ordem original da lista é preservada no resultado
    assert filter_by_prefix(['zeta', 'alfa', 'avião', 'beta'], 'a') == ['alfa', 'avião']


def test_c6_r1():
    # [R1/normal] a comparação diferencia maiúsculas de minúsculas
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_c7_r1():
    # [R1/normal] prefixo com múltiplos caracteres
    assert filter_by_prefix(['array', 'arrow', 'apple', 'ar'], 'arr') == ['array']


def test_c8_r1():
    # [R1/normal] string igual ao prefixo é retornada (começa com ele)
    assert filter_by_prefix(['a', 'ab', 'ba'], 'a') == ['a', 'ab']


def test_c9_r1():
    # [R1/normal] prefixo que ocorre no meio da string não conta como início
    assert filter_by_prefix(['banana', 'anagram', 'casa'], 'an') == ['anagram']


def test_c10_r1():
    # [R1/normal] prefixo com acento é tratado como caracteres comuns
    assert filter_by_prefix(['çarro', 'carro', 'ção'], 'ç') == ['çarro']


def test_c11_r1():
    # [R1/normal] strings com espaços e símbolos são comparadas literalmente
    assert filter_by_prefix(['a b', ' ab', 'a-b'], 'a ') == ['a b']


def test_c12_r1():
    # [R1/normal] string vazia na lista não começa com prefixo não vazio
    assert filter_by_prefix(['', 'a', 'ab'], 'a') == ['a', 'ab']


def test_c13_r1():
    # [R1/normal] prefixo mais longo que algumas strings filtra essas strings
    assert filter_by_prefix(['ab', 'abc', 'abcd'], 'abc') == ['abc', 'abcd']


def test_c14_r1():
    # [R1/normal] strings duplicadas são todas mantidas no resultado
    assert filter_by_prefix(['ab', 'ab', 'cd'], 'a') == ['ab', 'ab']


def test_c15_r1():
    # [R1/normal] lista com um único elemento que casa com o prefixo
    assert filter_by_prefix(['xyz'], 'x') == ['xyz']


def test_c16_r1():
    # [R1/fronteira] lista com um único elemento que não casa com o prefixo
    assert filter_by_prefix(['xyz'], 'a') == []


def test_c17_r1():
    # [R1/fronteira] prefixo vazio: toda string começa com a string vazia
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c18_r1():
    # [R1/fronteira] lista vazia com prefixo vazio retorna lista vazia
    assert filter_by_prefix([], '') == []


def test_c19_r1():
    # [R1/fronteira] prefixo mais longo que qualquer string não casa com nenhuma
    assert filter_by_prefix(['a', 'ab'], 'abcdef') == []


def test_c20_r1():
    # [R1/fronteira] prefixo de um caractere diferenciando string de um caractere de string maior
    assert filter_by_prefix(['a', 'aa', 'b'], 'a') == ['a', 'aa']


def test_c21_r1():
    # [R1/invalida] lista None não é uma lista de strings válida
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')


def test_c22_r1():
    # [R1/invalida] prefixo None não é uma string válida
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)
