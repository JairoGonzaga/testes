"""Testes gerados pela condição B2 (agente v2) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia (exemplo da docstring)
    assert filter_by_prefix([], 'a') == []


def test_c2_r1():
    # [R1/normal] Filtra strings que começam com o prefixo 'a' (exemplo da docstring)
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string começa com o prefixo: retorna lista vazia
    assert filter_by_prefix(['bcd', 'cde', 'xyz'], 'a') == []


def test_c4_r1():
    # [R1/normal] Todas as strings começam com o prefixo: todas são retornadas
    assert filter_by_prefix(['apple', 'apricot', 'ant'], 'a') == ['apple', 'apricot', 'ant']


def test_c5_r1():
    # [R1/normal] Preserva a ordem original dos elementos filtrados
    assert filter_by_prefix(['zeta', 'alpha', 'ab', 'azul'], 'a') == ['alpha', 'ab', 'azul']


def test_c6_r1():
    # [R1/normal] Diferencia maiúsculas de minúsculas: 'A' não casa com prefixo 'a'
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_c7_r1():
    # [R1/normal] Prefixo multi-caractere casa somente strings que começam com ele
    assert filter_by_prefix(['array', 'arr', 'ar', 'bar'], 'arr') == ['array', 'arr']


def test_c8_r1():
    # [R1/normal] Prefixo que ocorre no meio da string, mas não no início, não deve casar
    assert filter_by_prefix(['banana', 'cabana', 'anna'], 'ana') == []


def test_c9_r1():
    # [R1/normal] Strings idênticas ao prefixo são incluídas (começam com o prefixo)
    assert filter_by_prefix(['abc', 'ab', 'b'], 'abc') == ['abc']


def test_c10_r1():
    # [R1/normal] Lista com uma única string que casa com o prefixo
    assert filter_by_prefix(['xadrez'], 'x') == ['xadrez']


def test_c11_r1():
    # [R1/normal] Lista com uma única string que não casa com o prefixo
    assert filter_by_prefix(['xadrez'], 'y') == []


def test_c12_r1():
    # [R1/normal] Caracteres não alfabéticos como prefixo (dígitos e símbolos)
    assert filter_by_prefix(['1a', '2b', '1c', 'a1'], '1') == ['1a', '1c']


def test_c13_r1():
    # [R1/normal] Prefixo com caracteres acentuados (Unicode)
    assert filter_by_prefix(['ação', 'acao', 'álgebra', 'aí'], 'aç') == ['ação']


def test_c14_r1():
    # [R1/normal] Duplicatas na entrada são preservadas na saída
    assert filter_by_prefix(['a1', 'a1', 'b2', 'a1'], 'a') == ['a1', 'a1', 'a1']


def test_c15_r1():
    # [R1/fronteira] Prefixo vazio: toda string começa com a string vazia, todas retornadas
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c16_r1():
    # [R1/fronteira] Lista vazia com prefixo vazio retorna lista vazia
    assert filter_by_prefix([], '') == []


def test_c17_r1():
    # [R1/fronteira] String vazia na lista não casa com prefixo não vazio
    assert filter_by_prefix(['', 'a'], 'a') == ['a']


def test_c18_r1():
    # [R1/fronteira] Prefixo mais longo que a string: a string não pode começar com ele
    assert filter_by_prefix(['ab'], 'abc') == []


def test_c19_r1():
    # [R1/fronteira] Prefixo de um caractere a mais que a string que ainda casa (lado que casa do limite de tamanho)
    assert filter_by_prefix(['abc', 'ab'], 'ab') == ['abc', 'ab']


def test_c20_r1():
    # [R1/invalida] Prefixo None não é string: a função deve falhar ao tentar comparar prefixos
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)
