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
    # [R1/normal] Um único grupo com três níveis de aninhamento, como ((()))
    assert parse_nested_parens('((()))') == [3]


def test_c4_r1():
    # [R1/normal] Par simples sem aninhamento retorna nível 1
    assert parse_nested_parens('()') == [1]


def test_c5_r1():
    # [R1/normal] Grupos com parênteses sem aninhamento separados por espaço, todos nível 1
    assert parse_nested_parens('() () ()') == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Aninhamento profundo de quatro níveis em um grupo
    assert parse_nested_parens('(((())))') == [4]


def test_c7_r1():
    # [R1/normal] Grupos com profundidades crescentes e decrescentes em sequência
    assert parse_nested_parens('((())) (()) ()') == [3, 2, 1]


def test_c8_r1():
    # [R1/normal] Aninhamento assimétrico: profundidade máxima está no meio do grupo
    assert parse_nested_parens('(()(()))') == [3]


def test_c9_r1():
    # [R1/normal] Vários grupos idênticos produzem valores idênticos
    assert parse_nested_parens('(()) (()) (())') == [2, 2, 2]


def test_c10_r1():
    # [R1/normal] Grupo de profundidade 5 com nível máximo ao final
    assert parse_nested_parens('((((()))))') == [5]


def test_c11_r1():
    # [R1/normal] Grupos de profundidade variada em ordem não crescente
    assert parse_nested_parens('(((()))) () ((()))') == [4, 1, 3]


def test_c12_r1():
    # [R1/normal] Vários pares irmãos em um grupo: nível máximo é 2, não a soma
    assert parse_nested_parens('()()()()') == [1]


def test_c13_r1():
    # [R1/normal] Grupo com aninhamento e pares irmãos combinados
    assert parse_nested_parens('(()()(()))') == [3]


def test_c14_r1():
    # [R1/normal] Dois grupos com profundidade 2 e 3 em ordem inversa
    assert parse_nested_parens('(((())))  (())') == [4, 2]


def test_c15_r1():
    # [R1/normal] Quatro grupos de profundidades diferentes, verificando a ordem de saída
    assert parse_nested_parens('(()()()) ((())()()) (((()))) ()') == [2, 3, 4, 1]


def test_c16_r1():
    # [R1/fronteira] Entrada com um único par de parênteses no limite inferior de nível (1)
    assert parse_nested_parens('()') == [1]


def test_c17_r1():
    # [R1/fronteira] Limite: um nível a mais de aninhamento altera o resultado de 2 para 3
    assert parse_nested_parens('((()))') == [3]


def test_c18_r1():
    # [R1/fronteira] Limite: grupo de profundidade 2 logo abaixo do limite de 3
    assert parse_nested_parens('(())') == [2]


def test_c19_r1():
    # [R1/fronteira] Entrada vazia: nenhum grupo, lista vazia
    assert parse_nested_parens('') == []


def test_c20_r1():
    # [R1/fronteira] Espaços extras entre grupos não geram grupos adicionais
    assert parse_nested_parens('(()) ((()))') == [2, 3]


def test_c21_r1():
    # [R1/invalida] Parênteses não balanceados, abertura sem fechamento
    with pytest.raises(ValueError):
        parse_nested_parens('(()')
