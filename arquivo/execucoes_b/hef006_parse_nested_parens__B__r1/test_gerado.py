"""Testes gerados pela condição B (agente) para hef006_parse_nested_parens."""

import math

import pytest

from alvo import parse_nested_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: grupos com níveis de aninhamento variados separados por espaços
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_c2_r1():
    # [R1/normal] Um único grupo com dois níveis de aninhamento, como (()()) citado na regra
    assert parse_nested_parens('(()())') == [2]


def test_c3_r1():
    # [R1/normal] Um único grupo com três níveis de aninhamento, como ((())) citado na regra
    assert parse_nested_parens('((()))') == [3]


def test_c4_r1():
    # [R1/normal] Um único par de parênteses sem aninhamento retorna nível 1
    assert parse_nested_parens('()') == [1]


def test_c5_r1():
    # [R1/normal] Grupos sem aninhamento e com aninhamento alternados, mantendo a ordem de entrada
    assert parse_nested_parens('() (()) ()') == [1, 2, 1]


def test_c6_r1():
    # [R1/normal] Grupos separados por múltiplos espaços consecutivos são tratados como separadores
    assert parse_nested_parens('(())   ((()))') == [2, 3]


def test_c7_r1():
    # [R1/fronteira] String vazia não contém grupos, portanto a lista de resultados é vazia
    assert parse_nested_parens('') == []


def test_c8_r1():
    # [R1/fronteira] Profundidade de aninhamento grande (dez níveis) é contada corretamente
    assert parse_nested_parens('(((((((((())))))))))') == [10]


def test_c9_r1():
    # [R1/fronteira] Grupos com profundidades crescentes de 1 a 4 em sequência
    assert parse_nested_parens('() (()) ((())) (((())))') == [1, 2, 3, 4]
