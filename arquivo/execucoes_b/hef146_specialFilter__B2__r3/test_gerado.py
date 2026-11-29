"""Testes gerados pela condição B2 (agente v2) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: apenas 15 (>10, primeiro e último dígitos ímpares) conta; -73 tem 7 e 3 ímpares mas |−73|... ver C2; 14 e -15 não contam (14 tem primeiro dígito par; -15 é menor que 10 em
    assert specialFilter([15, -73, 14, -15]) == 1


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: 33 e 109 contam (>10, dígitos extremos ímpares); -2, -3, 45 e 21 não satisfazem todas as condições
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_c3_r1():
    # [R1/normal] Lista vazia não possui elementos que satisfaçam a condição
    assert specialFilter([]) == 0


def test_c4_r1():
    # [R1/normal] Um único número que satisfaz todas as condições (11: >10, primeiro e último dígitos 1 e 1 ímpares)
    assert specialFilter([11]) == 1


def test_c5_r1():
    # [R1/normal] Nenhum elemento satisfaz: todos têm primeiro ou último dígito par ou são <=10
    assert specialFilter([2, 4, 6, 8, 10]) == 0


def test_c6_r1():
    # [R1/normal] Todos os elementos satisfazem as condições (11, 33, 55, 77, 99)
    assert specialFilter([11, 33, 55, 77, 99]) == 5


def test_c7_r1():
    # [R1/fronteira] Limite inferior da condição 'maior que 10': o valor 10 não deve ser contado mesmo com dígitos ímpares nos extremos (não aplicável: 10 tem último dígito par)
    assert specialFilter([10]) == 0


def test_c8_r1():
    # [R1/fronteira] Valor 11 é o menor inteiro maior que 10 com primeiro e último dígitos ímpares; deve ser contado
    assert specialFilter([11]) == 1


def test_c9_r1():
    # [R1/fronteira] Valor 9 tem dígitos ímpares mas não é maior que 10; não deve ser contado
    assert specialFilter([9]) == 0


def test_c10_r1():
    # [R1/normal] Número com primeiro dígito ímpar e último par não conta (ex.: 12)
    assert specialFilter([12]) == 0


def test_c11_r1():
    # [R1/normal] Número com primeiro dígito par e último ímpar não conta (ex.: 21 tem primeiro 2 par - não deve contar)
    assert specialFilter([21]) == 0


def test_c12_r1():
    # [R1/normal] Número de três dígitos com extremos ímpares e meio par conta (ex.: 131)
    assert specialFilter([131]) == 1


def test_c13_r1():
    # [R1/normal] Número de três dígitos com extremos ímpares e meio ímpar conta (ex.: 357)
    assert specialFilter([357]) == 1


def test_c14_r1():
    # [R1/normal] Número com dígito final 9 e inicial 9, maior que 10 (ex.: 99) conta
    assert specialFilter([99]) == 1


def test_c15_r1():
    # [R1/normal] Número com primeiro dígito 1 e último dígito par (ex.: 102) não conta
    assert specialFilter([102]) == 0


def test_c16_r1():
    # [R1/normal] Número com todos os dígitos pares (ex.: 246) não conta
    assert specialFilter([246]) == 0


def test_c17_r1():
    # [R1/normal] Lista mista: 13 conta, 14 não, 15 conta, 16 não, 17 conta (3 elementos)
    assert specialFilter([13, 14, 15, 16, 17]) == 3


def test_c18_r1():
    # [R1/normal] Elementos repetidos devem ser contados cada um separadamente: 31 aparece duas vezes
    assert specialFilter([31, 31, 31]) == 3


def test_c19_r1():
    # [R1/normal] Número negativo com valor absoluto que satisfaz as condições (-11, dígitos 1 e 1): verifica tratamento de sinal conforme exemplo -73 da especificação, que conta
    assert specialFilter([-73]) == 1


def test_c20_r1():
    # [R1/normal] Número negativo com valor absoluto menor ou igual a 10 não conta (ex.: -3)
    assert specialFilter([-3]) == 0


def test_c21_r1():
    # [R1/normal] Número grande com extremos ímpares (ex.: 1000000000000001) conta
    assert specialFilter([1000000000000001]) == 1


def test_c22_r1():
    # [R1/normal] Número maior que 10 com último dígito par e primeiro ímpar não conta (ex.: 110)
    assert specialFilter([110]) == 0


def test_c23_r1():
    # [R1/invalida] Entrada que não é uma lista deve levantar erro ao tentar iterar sobre um inteiro
    with pytest.raises(TypeError):
        specialFilter(5)
