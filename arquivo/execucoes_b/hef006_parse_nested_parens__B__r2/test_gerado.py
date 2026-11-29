"""Testes gerados pela condição B (agente) para hef006_parse_nested_parens."""

import math

import pytest

from alvo import parse_nested_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: grupos com diferentes profundidades de aninhamento separados por espaços
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_c2_r1():
    # [R1/normal] Um único grupo com dois níveis de aninhamento, como (()()) citado na docstring
    assert parse_nested_parens('(()())') == [2]


def test_c3_r1():
    # [R1/normal] Um único grupo com três níveis de aninhamento, como ((())) citado na docstring
    assert parse_nested_parens('((()))') == [3]


def test_c4_r1():
    # [R1/normal] Parênteses sem aninhamento retornam profundidade 1
    assert parse_nested_parens('()') == [1]


def test_c5_r1():
    # [R1/normal] Vários grupos sem aninhamento, todos com profundidade 1
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_c6_r1():
    # [R1/fronteira] Entrada vazia não contém grupos e deve produzir lista vazia
    assert parse_nested_parens('') == []


def test_c7_r1():
    # [R1/fronteira] Grupo com aninhamento profundo, verificando que a profundidade máxima é medida corretamente
    assert parse_nested_parens('(((((())))))') == [6]


def test_c8_r1():
    # [R1/fronteira] Grupo com profundidade máxima no meio, não no início, e retorno ao nível zero antes do fim
    assert parse_nested_parens('(()(()))()') == [3, 1]
