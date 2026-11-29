"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef105_by_length."""

import math

import pytest

from alvo import by_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena, inverte e converte para nomes
    r = by_length([2, 1, 1, 4, 5, 8, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_c2_r1():
    # [R1/normal] Lista com um único dígito válido
    r = by_length([5])
    assert type(r).__name__ == 'list'
    assert r == ['Five']


def test_c3_r1():
    # [R1/normal] Lista já ordenada em ordem crescente com elementos distintos
    r = by_length([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Two', 'One']


def test_c4_r1():
    # [R1/normal] Lista em ordem decrescente, deve ser reordenada antes de inverter
    r = by_length([9, 7, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Seven', 'Three']


def test_c5_r1():
    # [R1/normal] Valores repetidos entre 1 e 9 devem aparecer repetidos no resultado
    r = by_length([4, 4, 4])
    assert type(r).__name__ == 'list'
    assert r == ['Four', 'Four', 'Four']


def test_c6_r1():
    # [R1/normal] Todos os nove dígitos em ordem embaralhada
    r = by_length([9, 3, 7, 1, 5, 2, 8, 4, 6])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c7_r1():
    # [R1/normal] Mistura de valores válidos cobrindo extremos 1 e 9
    r = by_length([9, 1])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'One']


def test_c8_r1():
    # [R1/normal] Lista com apenas o dígito 9
    r = by_length([9])
    assert type(r).__name__ == 'list'
    assert r == ['Nine']


def test_c9_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    r = by_length([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c10_r1():
    # [R1/fronteira] Valor 0 logo abaixo do limite inferior 1 deve ser ignorado
    r = by_length([0, 1])
    assert type(r).__name__ == 'list'
    assert r == ['One']


def test_c11_r1():
    # [R1/fronteira] Valor 10 logo acima do limite superior 9 deve ser ignorado
    r = by_length([9, 10])
    assert type(r).__name__ == 'list'
    assert r == ['Nine']


def test_c12_r1():
    # [R1/fronteira] Limite inferior 1 e superior 9 incluídos, valores 0 e 10 fora
    r = by_length([10, 1, 0, 9])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'One']


def test_c13_r1():
    # [R1/invalida] Número negativo deve ser ignorado (exemplo da docstring)
    r = by_length([1, -1, 55])
    assert type(r).__name__ == 'list'
    assert r == ['One']


def test_c14_r1():
    # [R1/invalida] Somente valores fora do intervalo 1 a 9 resulta em lista vazia
    r = by_length([-5, 0, 10, 100])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/invalida] Valor grande fora do intervalo misturado com válido
    r = by_length([3, 55, 2])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Two']


def test_c16_r1():
    # [R1/invalida] Negativo de módulo 1 (-1) misturado a válidos, ignorado
    r = by_length([-1, 2, -2, 1])
    assert type(r).__name__ == 'list'
    assert r == ['Two', 'One']


def test_c17_r1():
    # [R1/normal] Dois elementos válidos e um inválido no meio
    r = by_length([2, 100, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Two']


def test_c18_r1():
    # [R1/normal] Lista de tamanho par com dígitos alternados
    r = by_length([6, 2, 6, 2])
    assert type(r).__name__ == 'list'
    assert r == ['Six', 'Six', 'Two', 'Two']


def test_c19_r1():
    # [R1/normal] Lista de tamanho ímpar com dígitos repetidos
    r = by_length([7, 7, 3, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Seven', 'Seven', 'Three', 'Three', 'Three']


def test_c20_r1():
    # [R1/invalida] Todos os valores inválidos, incluindo vários zeros e negativos
    r = by_length([0, 0, -3, 12])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/normal] Sequência 8, 1, 5 para verificar ordenação antes da inversão
    r = by_length([8, 1, 5])
    assert type(r).__name__ == 'list'
    assert r == ['Eight', 'Five', 'One']


def test_c22_r1():
    # [R1/normal] Dígitos 2 e 3 repetidos em posições diferentes
    r = by_length([3, 2, 3, 2])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Three', 'Two', 'Two']
