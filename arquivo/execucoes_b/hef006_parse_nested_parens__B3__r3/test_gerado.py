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
    # [R1/normal] Um único grupo com profundidade máxima de dois níveis
    r = parse_nested_parens('(()())')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c3_r1():
    # [R1/normal] Um único grupo com três níveis de aninhamento
    r = parse_nested_parens('((()))')
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c4_r1():
    # [R1/normal] Um único par de parênteses simples tem profundidade um
    r = parse_nested_parens('()')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c5_r1():
    # [R1/normal] Grupos sequenciais sem aninhamento, todos com profundidade um
    r = parse_nested_parens('() () ()')
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Profundidade cresce gradualmente em grupos consecutivos
    r = parse_nested_parens('() (()) ((())) (((())))')
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c7_r1():
    # [R1/normal] Grupo com aninhamento assimétrico, profundidade determinada pelo ramo mais fundo
    r = parse_nested_parens('(()((())))')
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c8_r1():
    # [R1/normal] Vários grupos com a mesma profundidade máxima
    r = parse_nested_parens('(()) (()) (())')
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2]


def test_c9_r1():
    # [R1/normal] Grupos separados por múltiplos espaços devem ser tratados como separadores
    r = parse_nested_parens('(())  ()')
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c10_r1():
    # [R1/fronteira] String vazia: nenhum grupo, resultado esperado é lista vazia
    r = parse_nested_parens('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Espaço apenas, sem grupos de parênteses
    r = parse_nested_parens(' ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Espaços no início e no fim da string não devem gerar grupos extras
    r = parse_nested_parens('  (()) ()  ')
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c13_r1():
    # [R1/fronteira] Aninhamento profundo de dez níveis
    r = parse_nested_parens('(((((((((())))))))))')
    assert type(r).__name__ == 'list'
    assert r == [10]


def test_c15_r1():
    # [R1/fronteira] Grupo de profundidade um seguido de grupo de profundidade dois, limite entre níveis
    r = parse_nested_parens('() (())')
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c16_r1():
    # [R1/fronteira] Grupo de profundidade dois seguido de grupo de profundidade um, limite entre níveis
    r = parse_nested_parens('(()) ()')
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c17_r1():
    # [R1/normal] Muitos grupos pequenos misturados com profundidades variadas
    r = parse_nested_parens('() (()) () ((())) (()()) ()')
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 3, 2, 1]


def test_c18_r1():
    # [R1/normal] Grupo com parênteses adjacentes em sequência sem espaço interno
    r = parse_nested_parens('()()()')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c19_r1():
    # [R1/normal] Aninhamento de dois níveis seguido de grupo de um nível sem espaço entre eles
    r = parse_nested_parens('(())()')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c20_r1():
    # [R1/invalida] Parênteses desbalanceados: abertura sem fechamento, regra não define resultado
    r = parse_nested_parens('(()')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c21_r1():
    # [R1/invalida] Parênteses de fechamento sem abertura correspondente
    r = parse_nested_parens('())(')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c22_r1():
    # [R1/invalida] Caractere não parêntese dentro de um grupo
    r = parse_nested_parens('(a)')
    assert type(r).__name__ == 'list'
    assert r == [1]
