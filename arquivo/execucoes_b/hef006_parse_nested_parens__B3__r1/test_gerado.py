"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef006_parse_nested_parens."""

import math

import pytest

from alvo import parse_nested_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com quatro grupos de profundidades distintas
    r = parse_nested_parens('(()()) ((())) () ((())()())')
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 1, 3]


def test_c2_r1():
    # [R1/normal] Grupo único com dois níveis de aninhamento
    r = parse_nested_parens('(()())')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c3_r1():
    # [R1/normal] Grupo único com três níveis de aninhamento
    r = parse_nested_parens('((()))')
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c4_r1():
    # [R1/normal] Par simples sem aninhamento resulta em profundidade 1
    r = parse_nested_parens('()')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c5_r1():
    # [R1/normal] Grupos sem aninhamento, todos de profundidade 1
    r = parse_nested_parens('() () ()')
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Aninhamento profundo de quatro níveis em um único grupo
    r = parse_nested_parens('(((())))')
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c7_r1():
    # [R1/normal] Profundidade máxima ocorre no meio de um grupo com ramos laterais
    r = parse_nested_parens('(()(()))')
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c8_r1():
    # [R1/normal] Grupos de profundidades crescentes separados por espaço
    r = parse_nested_parens('() (()) ((()))')
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c9_r1():
    # [R1/normal] Grupos de profundidades decrescentes separados por espaço
    r = parse_nested_parens('((())) (()) ()')
    assert type(r).__name__ == 'list'
    assert r == [3, 2, 1]


def test_c10_r1():
    # [R1/normal] Vários espaços consecutivos entre grupos não alteram o resultado
    r = parse_nested_parens('(())  ()')
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c11_r1():
    # [R1/fronteira] Limite inferior: string vazia (sem grupos)
    r = parse_nested_parens('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Limite inferior: apenas um espaço, sem grupos
    r = parse_nested_parens(' ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Espaços no início e no fim não geram grupos extras
    r = parse_nested_parens(' (()) ')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c15_r1():
    # [R1/fronteira] Grupo de profundidade 2 é o limite entre nível raso e nível aninhado
    r = parse_nested_parens('(())')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c16_r1():
    # [R1/fronteira] Profundidade 1 imediatamente antes de profundidade 2 em grupos separados
    r = parse_nested_parens('() (())')
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c17_r1():
    # [R1/invalida] Parênteses não balanceados: apenas abertura
    r = parse_nested_parens('((')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c18_r1():
    # [R1/invalida] Parênteses não balanceados: fechamento antes da abertura
    r = parse_nested_parens(')(')
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c19_r1():
    # [R1/invalida] Caractere estranho dentro de um grupo
    r = parse_nested_parens('(a)')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c20_r1():
    # [R1/normal] Grupo com profundidade 3 seguido de grupo com profundidade 2
    r = parse_nested_parens('((())) (())')
    assert type(r).__name__ == 'list'
    assert r == [3, 2]


def test_c21_r1():
    # [R1/normal] Vários grupos de profundidade 1 entre um grupo de profundidade 2
    r = parse_nested_parens('() (()) () ()')
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 1]


def test_c22_r1():
    # [R1/normal] Grupo com profundidade 5 para verificar aninhamento além de 4
    r = parse_nested_parens('((((()))))')
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c23_r1():
    # [R1/normal] Grupo vazio de parênteses intercalado com grupo aninhado
    r = parse_nested_parens('(()) () ((()))')
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 3]


def test_c24_r1():
    # [R1/normal] Dois grupos idênticos de profundidade 2
    r = parse_nested_parens('(()) (())')
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c25_r1():
    # [R1/invalida] Fechamento extra depois de grupo balanceado
    r = parse_nested_parens('()) ')
    assert type(r).__name__ == 'list'
    assert r == [1]
