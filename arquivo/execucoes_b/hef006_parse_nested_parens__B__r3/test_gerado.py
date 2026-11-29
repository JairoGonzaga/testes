"""Testes gerados pela condição B (agente) para hef006_parse_nested_parens."""

import math

import pytest

from alvo import parse_nested_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: múltiplos grupos separados por espaço, profundidades máximas 2, 3, 1, 3
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_c2_r1():
    # [R1/normal] Um único grupo com dois níveis de aninhamento, como (()())
    assert parse_nested_parens('(()())') == [2]


def test_c3_r1():
    # [R1/normal] Um único grupo com três níveis de aninhamento, como ((()))
    assert parse_nested_parens('((()))') == [3]


def test_c4_r1():
    # [R1/normal] Parênteses sem aninhamento, par simples '()' tem profundidade 1
    assert parse_nested_parens('()') == [1]


def test_c5_r1():
    # [R1/normal] Grupos sem aninhamento separados por espaço devem retornar profundidade 1 cada
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Aninhamento profundo em um grupo e raso em outro, verificando a ordem da saída
    assert parse_nested_parens('(((((()))))) ()') == [6, 1]


def test_c7_r1():
    # [R1/fronteira] String vazia: não há grupos, portanto a lista de saída deve ser vazia
    assert parse_nested_parens('') == []


def test_c8_r1():
    # [R1/fronteira] Apenas espaços: não há grupos de parênteses, lista vazia
    assert parse_nested_parens('   ') == []


def test_c9_r1():
    # [R1/fronteira] Espaços extras entre grupos não devem gerar entradas adicionais na saída
    assert parse_nested_parens('  (())   ()  ') == [2, 1]


def test_c10_r1():
    # [R1/fronteira] Grupo com profundidade de aninhamento zero não é possível com parênteses balanceados; caso mínimo de um par já é profundidade 1
    assert parse_nested_parens('()()') == [1]
