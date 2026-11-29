"""Testes gerados pela condição B (agente) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia, independentemente do prefixo.
    assert filter_by_prefix([], 'a') == []


def test_c2_r1():
    # [R1/normal] Filtra apenas as strings que começam com o prefixo 'a', preservando a ordem original.
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string da lista começa com o prefixo, deve retornar lista vazia.
    assert filter_by_prefix(['bcd', 'cde'], 'a') == []


def test_c4_r1():
    # [R1/normal] Todas as strings começam com o prefixo, todas devem ser retornadas.
    assert filter_by_prefix(['abc', 'abd', 'a'], 'a') == ['abc', 'abd', 'a']


def test_c5_r1():
    # [R1/normal] Distinção entre maiúsculas e minúsculas: 'A' não começa com o prefixo 'a'.
    assert filter_by_prefix(['Abc', 'abc'], 'a') == ['abc']


def test_c6_r1():
    # [R1/fronteira] Prefixo vazio: toda string começa com o prefixo vazio, portanto todas são retornadas.
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c7_r1():
    # [R1/fronteira] String igual ao prefixo deve ser incluída (começa com o prefixo).
    assert filter_by_prefix(['abc', 'ab', 'b'], 'abc') == ['abc']


def test_c8_r1():
    # [R1/fronteira] Prefixo maior que a string não deve casar com ela.
    assert filter_by_prefix(['ab'], 'abc') == []


def test_c9_r1():
    # [R1/fronteira] Lista com uma única string que casa com o prefixo.
    assert filter_by_prefix(['abc'], 'a') == ['abc']


def test_c10_r1():
    # [R1/fronteira] Lista com uma única string que não casa com o prefixo.
    assert filter_by_prefix(['xyz'], 'a') == []


def test_c11_r1():
    # [R1/fronteira] Strings vazias na lista só são retornadas se o prefixo for vazio.
    assert filter_by_prefix(['', 'a'], 'a') == ['a']
