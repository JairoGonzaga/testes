"""Testes gerados pela condição B (agente) para hef029_filter_by_prefix."""

import math

import pytest

from alvo import filter_by_prefix


def test_c1_r1():
    # [R1/normal] Lista vazia deve retornar lista vazia, independentemente do prefixo
    assert filter_by_prefix([], 'a') == []


def test_c2_r1():
    # [R1/normal] Filtra apenas as strings que começam com o prefixo 'a', preservando a ordem original (exemplo da docstring)
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_c3_r1():
    # [R1/normal] Nenhuma string da lista começa com o prefixo, deve retornar lista vazia
    assert filter_by_prefix(['bcd', 'cde'], 'a') == []


def test_c4_r1():
    # [R1/normal] Todas as strings começam com o prefixo, todas devem ser retornadas na mesma ordem
    assert filter_by_prefix(['apple', 'ape', 'a'], 'a') == ['apple', 'ape', 'a']


def test_c5_r1():
    # [R1/normal] Diferença entre maiúsculas e minúsculas: 'A' não começa com 'a', deve ser excluída
    assert filter_by_prefix(['Abc', 'abc'], 'a') == ['abc']


def test_c6_r1():
    # [R1/fronteira] Prefixo vazio: toda string começa com a string vazia, então todas devem ser retornadas
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_c7_r1():
    # [R1/fronteira] String igual ao prefixo deve ser incluída (começar com é verdadeiro para igualdade)
    assert filter_by_prefix(['abc', 'ab', 'b'], 'abc') == ['abc']


def test_c8_r1():
    # [R1/fronteira] Prefixo mais longo que a string não deve casar com ela
    assert filter_by_prefix(['ab', 'abc'], 'abcd') == []


def test_c9_r1():
    # [R1/normal] Prefixo que ocorre no meio da string, mas não no início, não deve casar
    assert filter_by_prefix(['xabc', 'abcx'], 'abc') == ['abcx']


def test_c10_r1():
    # [R1/normal] Lista com strings repetidas: todas as ocorrências que casam devem ser mantidas
    assert filter_by_prefix(['ab', 'ab', 'cd'], 'a') == ['ab', 'ab']
