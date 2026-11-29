"""Testes gerados pela condição B (agente) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia, independentemente do prefixo
    assert filter_by_prefix([], 'a') == []


def test_c2_r1():
    # [R1/normal] Filtra apenas as strings que começam com o prefixo fornecido, preservando a ordem original (exemplo da docstring)
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string da lista começa com o prefixo, deve retornar lista vazia
    assert filter_by_prefix(['bcd', 'cde', 'xyz'], 'a') == []


def test_c4_r1():
    # [R1/normal] Todas as strings começam com o prefixo, deve retornar todas, na mesma ordem
    assert filter_by_prefix(['apple', 'ant', 'aardvark'], 'a') == ['apple', 'ant', 'aardvark']


def test_c5_r1():
    # [R1/normal] Prefixo de múltiplos caracteres filtra corretamente pelo início da string
    assert filter_by_prefix(['abc', 'abd', 'ab', 'b'], 'ab') == ['abc', 'abd', 'ab']


def test_c6_r1():
    # [R1/fronteira] Prefixo vazio é prefixo de toda string, portanto todas devem ser retornadas
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c7_r1():
    # [R1/fronteira] Lista vazia com prefixo vazio deve retornar lista vazia
    assert filter_by_prefix([], '') == []


def test_c8_r1():
    # [R1/fronteira] String igual ao prefixo deve ser incluída (começa com ela mesma)
    assert filter_by_prefix(['abc', 'ab', 'b'], 'abc') == ['abc']


def test_c9_r1():
    # [R1/fronteira] Prefixo mais longo que a string não deve casar, e a string não deve ser incluída
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_c10_r1():
    # [R1/normal] Diferença de maiúsculas e minúsculas deve ser considerada na comparação de prefixo
    assert filter_by_prefix(['Abc', 'abc', 'ABC'], 'a') == ['abc']


def test_c11_r1():
    # [R1/normal] Strings duplicadas que casam com o prefixo devem aparecer repetidas no resultado
    assert filter_by_prefix(['aa', 'aa', 'b'], 'a') == ['aa', 'aa']
