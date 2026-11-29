"""Testes gerados pela condição B2 (agente v2) para hef105_by_length."""

import math

import pytest

from alvo import by_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordenar, inverter e converter dígitos 1-9 para nomes
    assert by_length([2, 1, 1, 4, 5, 8, 2, 3]) == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_c2_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert by_length([]) == []


def test_c3_r1():
    # [R1/normal] Números estranhos (negativos e >9) são ignorados
    assert by_length([1, -1, 55]) == ['One']


def test_c4_r1():
    # [R1/normal] Lista somente com valores fora do intervalo 1-9 retorna lista vazia
    assert by_length([-5, 0, 10, 100]) == []


def test_c5_r1():
    # [R1/normal] Único elemento válido 1 retorna ['One']
    assert by_length([1]) == ['One']


def test_c6_r1():
    # [R1/normal] Único elemento válido 9 retorna ['Nine']
    assert by_length([9]) == ['Nine']


def test_c7_r1():
    # [R1/normal] Todos os dígitos de 1 a 9 em ordem embaralhada, ordenados, invertidos e convertidos
    assert by_length([5, 3, 9, 1, 7, 2, 8, 4, 6]) == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c8_r1():
    # [R1/normal] Elementos repetidos são mantidos e convertidos
    assert by_length([3, 3, 3]) == ['Three', 'Three', 'Three']


def test_c9_r1():
    # [R1/normal] Lista já ordenada decrescente: resultado é a ordem crescente convertida
    assert by_length([9, 8, 7]) == ['Nine', 'Eight', 'Seven']


def test_c10_r1():
    # [R1/normal] Lista já ordenada crescente é invertida após ordenação
    assert by_length([1, 2, 3]) == ['Three', 'Two', 'One']


def test_c11_r1():
    # [R1/normal] Valores válidos misturados com inválidos: apenas os válidos aparecem
    assert by_length([10, 4, 0, 7, -2, 2]) == ['Seven', 'Four', 'Two']


def test_c12_r1():
    # [R1/fronteira] Limite inferior: 0 é ignorado, 1 é aceito
    assert by_length([0, 1]) == ['One']


def test_c13_r1():
    # [R1/fronteira] Limite superior: 9 é aceito, 10 é ignorado
    assert by_length([9, 10]) == ['Nine']


def test_c14_r1():
    # [R1/fronteira] Logo abaixo do limite inferior (0) é ignorado
    assert by_length([0]) == []


def test_c15_r1():
    # [R1/fronteira] Logo acima do limite superior (10) é ignorado
    assert by_length([10]) == []


def test_c16_r1():
    # [R1/fronteira] Limites 1 e 9 juntos com inválidos 0 e 10 ao redor
    assert by_length([0, 9, 10, 1]) == ['Nine', 'One']


def test_c17_r1():
    # [R1/normal] Negativo imediatamente abaixo de 1 é ignorado
    assert by_length([-1, 2]) == ['Two']


def test_c18_r1():
    # [R1/normal] Valores grandes fora do intervalo são ignorados
    assert by_length([100, 2, 1000, 8]) == ['Eight', 'Two']


def test_c19_r1():
    # [R1/normal] Ordenação e inversão com dígitos variados e repetidos
    assert by_length([6, 6, 2, 9, 1, 6]) == ['Nine', 'Six', 'Six', 'Six', 'Two', 'One']


def test_c20_r1():
    # [R1/normal] Somente um valor inválido grande retorna lista vazia
    assert by_length([55]) == []


def test_c21_r1():
    # [R1/normal] Sequência com todos os nove dígitos repetidos duas vezes
    assert by_length([2, 2, 4, 4]) == ['Four', 'Four', 'Two', 'Two']
