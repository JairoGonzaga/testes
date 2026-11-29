"""Testes gerados pela condição B2 (agente v2) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: [15, -73, 14, -15] — 15 (1 e 5 ímpares, >10) e -73 (|-73|: 7 e 3 ímpares, >10) contam; 14 tem último dígito par; -15 não é >10. Esperado 1 apenas se -73 não contar: pela regra
    assert specialFilter([15, -73, 14, -15]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: [33, -2, -3, 45, 21, 109] — 33 e 45 e 21 e 109 têm primeiro e último dígitos ímpares e são >10 só para 33, 45, 21, 109; esperado 2 conforme docstring.
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_c3_r1():
    # [R1/normal] Lista vazia não possui elementos que satisfaçam a condição, retorno 0.
    assert specialFilter([]) == 0


def test_c4_r1():
    # [R1/normal] Um único elemento que satisfaz a condição: 11 (>10, primeiro e último dígitos 1 e 1 ímpares).
    assert specialFilter([11]) == 1


def test_c5_r1():
    # [R1/normal] Nenhum elemento satisfaz: todos são <=10.
    assert specialFilter([1, 3, 5, 7, 9]) == 0


def test_c6_r1():
    # [R1/fronteira] Valor exatamente 10 não é maior que 10; primeiro e último dígito são 1 e 0 (0 par) — não conta.
    assert specialFilter([10]) == 0


def test_c7_r1():
    # [R1/fronteira] Valor 11 logo acima do limite de 10: >10 e dígitos 1 e 1 ímpares — conta.
    assert specialFilter([11]) == 1


def test_c8_r1():
    # [R1/fronteira] Valor 9 é ímpar nos dígitos mas não é >10 — não conta.
    assert specialFilter([9]) == 0


def test_c9_r1():
    # [R1/fronteira] Primeiro dígito ímpar (1) e último dígito par (2) em 12 — não conta.
    assert specialFilter([12]) == 0


def test_c10_r1():
    # [R1/fronteira] Primeiro dígito par (2) e último ímpar (3) em 23 — não conta.
    assert specialFilter([23]) == 0


def test_c11_r1():
    # [R1/normal] Número de um só dígito ímpar com valor >10 é impossível; verifica dois dígitos ímpares 13 (1 e 3) — conta.
    assert specialFilter([13]) == 1


def test_c12_r1():
    # [R1/normal] Número com primeiro e último dígitos ímpares e três dígitos, 135 — conta.
    assert specialFilter([135]) == 1


def test_c13_r1():
    # [R1/normal] Número com dígito do meio par mas extremos ímpares, 141 (1 e 1 ímpares, >10) — conta, pois só extremos importam.
    assert specialFilter([141]) == 1


def test_c14_r1():
    # [R1/normal] Número com extremos pares e meio ímpar, 282 — não conta.
    assert specialFilter([282]) == 0


def test_c15_r1():
    # [R1/normal] Negativos: -19 tem |valor| 19 >10 e dígitos 1 e 9 ímpares — pela regra de números maiores que 10, -19 não é >10, portanto não conta.
    assert specialFilter([-19]) == 0


def test_c16_r1():
    # [R1/normal] Lista mista: 17, 18, 19, 20 — apenas 17 (1 e 7 ímpares, >10) e 19 (1 e 9 ímpares, >10) contam.
    assert specialFilter([17, 18, 19, 20]) == 2


def test_c17_r1():
    # [R1/normal] Repetição de elementos válidos conta cada ocorrência: [11, 11, 11] resulta em 3.
    assert specialFilter([11, 11, 11]) == 3


def test_c18_r1():
    # [R1/normal] Todos os elementos satisfazem: [33, 55, 77, 99] resulta em 4.
    assert specialFilter([33, 55, 77, 99]) == 4


def test_c19_r1():
    # [R1/normal] Valor grande 999999 com extremos ímpares e >10 — conta.
    assert specialFilter([999999]) == 1


def test_c20_r1():
    # [R1/invalida] Entrada None não é uma lista de números; a função deve falhar ao iterar.
    with pytest.raises(TypeError):
        specialFilter(None)
