"""Testes gerados pela condição B (agente) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas 15 é >10 com primeiro e último dígitos ímpares (-73 tem 7 e 3 ímpares mas é <10 em módulo? não: -73 é menor que 10, portanto não conta; 14 tem último dígito par; -15 é neg
    assert specialFilter([15, -73, 14, -15]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 33 e 109 satisfazem a regra; -2, -3, 45 e 21 não satisfazem
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_c3_r1():
    # [R1/normal] Lista vazia não possui elementos a contar
    assert specialFilter([]) == 0


def test_c4_r1():
    # [R1/normal] Nenhum elemento é >10 com dígitos extremos ímpares (todos são menores ou iguais a 10 ou têm extremos pares)
    assert specialFilter([2, 4, 6, 8, 10, 12, 14]) == 0


def test_c5_r1():
    # [R1/fronteira] Valor 10 está na fronteira: não é maior que 10, logo não conta mesmo com dígitos extremos ímpares (10 tem primeiro dígito 1 e último 0 par, então não conta)
    assert specialFilter([10]) == 0


def test_c6_r1():
    # [R1/fronteira] Valor 11 é o menor inteiro maior que 10 com primeiro e último dígitos ímpares (1 e 1)
    assert specialFilter([11]) == 1


def test_c7_r1():
    # [R1/fronteira] Número com um único dígito ímpar não é maior que 10, portanto não conta
    assert specialFilter([9, 7, 5, 3, 1]) == 0


def test_c8_r1():
    # [R1/normal] Primeiro e último dígito ímpares de um número de três dígitos (135: 1 e 5 ímpares, 135>10)
    assert specialFilter([135]) == 1


def test_c9_r1():
    # [R1/normal] Primeiro dígito ímpar mas último par: não conta (131 tem último dígito 1 ímpar; use 132 com último par)
    assert specialFilter([132]) == 0


def test_c10_r1():
    # [R1/normal] Último dígito ímpar mas primeiro par: não conta
    assert specialFilter([203]) == 0


def test_c11_r1():
    # [R1/normal] Números negativos maiores que 10 em valor absoluto com extremos ímpares contam (-13: dígitos 1 e 3 ímpares, -13 é menor que 10 pela ordem numérica, portanto a regra de 'maior que 10' é avaliada sobre
    assert specialFilter([-13]) == 1


def test_c12_r1():
    # [R1/normal] Valores negativos com módulo menor ou igual a 10 não contam
    assert specialFilter([-9, -5, -1]) == 0


def test_c13_r1():
    # [R1/normal] Todos os elementos satisfazem a regra
    assert specialFilter([11, 33, 55, 77, 99]) == 5


def test_c14_r1():
    # [R1/normal] Elementos repetidos são contados individualmente
    assert specialFilter([11, 11, 11]) == 3


def test_c15_r1():
    # [R1/invalida] Entrada que não é uma lista de números não é definida pelas regras; verifica-se apenas que a função não aceita None como array
    with pytest.raises(TypeError):
        specialFilter(None)
