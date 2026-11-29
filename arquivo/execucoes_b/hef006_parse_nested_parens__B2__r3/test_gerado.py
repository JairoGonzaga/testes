"""Testes gerados pela condição B2 (agente v2) para hef006_parse_nested_parens."""

import math

import pytest

from alvo import parse_nested_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: múltiplos grupos separados por espaço
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_c2_r1():
    # [R1/normal] Um único grupo com dois níveis de aninhamento, como (()())
    assert parse_nested_parens('(()())') == [2]


def test_c3_r1():
    # [R1/normal] Um único grupo com três níveis, como ((()))
    assert parse_nested_parens('((()))') == [3]


def test_c4_r1():
    # [R1/normal] Par de parênteses simples sem aninhamento resulta em profundidade 1
    assert parse_nested_parens('()') == [1]


def test_c5_r1():
    # [R1/normal] Grupos sem aninhamento consecutivos, cada um com profundidade 1
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Grupos com profundidades crescentes em ordem decrescente
    assert parse_nested_parens('((((())))) (((())))) ((())) (())') == [5, 4, 3, 2]


def test_c7_r1():
    # [R1/normal] Aninhamento profundo em um único grupo com parênteses intercalados
    assert parse_nested_parens('(((()())))') == [4]


def test_c8_r1():
    # [R1/normal] Profundidade máxima ocorre no meio do grupo, não no início
    assert parse_nested_parens('()(()(()))()') == [3]


def test_c9_r1():
    # [R1/normal] Grupos separados por um espaço simples, com profundidades variadas
    assert parse_nested_parens('(()) ()') == [2, 1]


def test_c10_r1():
    # [R1/normal] Vários grupos com a mesma profundidade máxima
    assert parse_nested_parens('(()) (()) (())') == [2, 2, 2]


def test_c11_r1():
    # [R1/normal] Grupos de profundidade 1 intercalados com grupos de profundidade maior
    assert parse_nested_parens('() (()) () ((()))') == [1, 2, 1, 3]


def test_c12_r1():
    # [R1/normal] Aninhamento irregular com ramos de profundidades diferentes dentro do mesmo grupo
    assert parse_nested_parens('(()(())()(()))') == [3]


def test_c13_r1():
    # [R1/fronteira] Entrada vazia não contém grupos e deve resultar em lista vazia
    assert parse_nested_parens('') == []


def test_c14_r1():
    # [R1/fronteira] Somente espaços não formam grupos e resultam em lista vazia
    assert parse_nested_parens('   ') == []


def test_c15_r1():
    # [R1/fronteira] Espaços extras entre grupos não geram grupos vazios na saída
    assert parse_nested_parens('(())   ()') == [2, 1]


def test_c16_r1():
    # [R1/fronteira] Limite inferior de profundidade: um parêntese de abertura seguido do fechamento, mínimo de um nível
    assert parse_nested_parens('()()()()') == [1]


def test_c17_r1():
    # [R1/fronteira] Um único grupo com aninhamento profundo de dez níveis
    assert parse_nested_parens('(((((((((())))))))))') == [10]


def test_c18_r1():
    # [R1/fronteira] Profundidade um e dois lados a lado no mesmo grupo de entrada, verificando o limite entre 1 e 2
    assert parse_nested_parens('() (())') == [1, 2]


def test_c19_r1():
    # [R1/invalida] Entrada não string deve gerar erro de tipo
    with pytest.raises(TypeError):
        parse_nested_parens(123)


def test_c20_r1():
    # [R1/invalida] Entrada None não é uma string e deve gerar erro de tipo
    with pytest.raises(TypeError):
        parse_nested_parens(None)
