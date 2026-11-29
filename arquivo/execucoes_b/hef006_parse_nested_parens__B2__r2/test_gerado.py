"""Testes gerados pela condição B2 (agente v2) para hef006_parse_nested_parens."""

import math

import pytest

from alvo import parse_nested_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: múltiplos grupos separados por espaço, profundidades 2, 3, 1, 3
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_c2_r1():
    # [R1/normal] Único grupo com dois níveis de aninhamento, conforme exemplo '(()())'
    assert parse_nested_parens('(()())') == [2]


def test_c3_r1():
    # [R1/normal] Único grupo com três níveis de aninhamento, conforme exemplo '((()))'
    assert parse_nested_parens('((()))') == [3]


def test_c4_r1():
    # [R1/normal] Parênteses simples sem aninhamento retornam profundidade 1
    assert parse_nested_parens('()') == [1]


def test_c5_r1():
    # [R1/normal] Vários grupos simples sem aninhamento, cada um com profundidade 1
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Grupos com profundidades crescentes, verificando a ordem de saída
    assert parse_nested_parens('() (()) ((())) (((())))') == [1, 2, 3, 4]


def test_c7_r1():
    # [R1/normal] Grupos com profundidades decrescentes, verificando a ordem de saída
    assert parse_nested_parens('(((()))) ((())) (()) ()') == [4, 3, 2, 1]


def test_c8_r1():
    # [R1/normal] Aninhamento profundo em um único grupo com quatro níveis
    assert parse_nested_parens('(((())))') == [4]


def test_c9_r1():
    # [R1/normal] Profundidade máxima ocorre no meio do grupo, não no início
    assert parse_nested_parens('()(())()') == [2]


def test_c10_r1():
    # [R1/normal] Grupo com blocos paralelos e aninhamento de dois níveis em um deles
    assert parse_nested_parens('(()()(()))') == [3]


def test_c11_r1():
    # [R1/normal] Vários grupos de mesma profundidade máxima repetida
    assert parse_nested_parens('(()) (()) (())') == [2, 2, 2]


def test_c12_r1():
    # [R1/normal] Grupos com espaços extras entre eles ainda são separados corretamente
    assert parse_nested_parens('(()) ()') == [2, 1]


def test_c13_r1():
    # [R1/fronteira] Entrada vazia não contém grupos, retorna lista vazia
    assert parse_nested_parens('') == []


def test_c14_r1():
    # [R1/fronteira] Somente espaços não formam grupos, retorna lista vazia
    assert parse_nested_parens('   ') == []


def test_c15_r1():
    # [R1/fronteira] Grupo de profundidade 1 no limite inferior de um parêntese por par
    assert parse_nested_parens('()') == [1]


def test_c16_r1():
    # [R1/fronteira] Fronteira entre profundidade 1 e 2: dois pares separados versus aninhados
    assert parse_nested_parens('()() (())') == [1, 1, 2]


def test_c17_r1():
    # [R1/fronteira] Grupo com aninhamento longo de dez níveis, verificando o limite de contagem
    assert parse_nested_parens('(((((((((())))))))))') == [10]


def test_c18_r1():
    # [R1/fronteira] Espaço no início e no fim da entrada não gera grupo espúrio
    assert parse_nested_parens(' (()) ') == [2]


def test_c19_r1():
    # [R1/invalida] Parênteses sem fechamento correspondente não formam grupo válido
    with pytest.raises(ValueError):
        parse_nested_parens('(()')


def test_c20_r1():
    # [R1/invalida] Fechamento sem abertura correspondente é entrada inválida
    with pytest.raises(ValueError):
        parse_nested_parens('())(')
