"""Testes gerados pela condição B (agente) para hef105_by_length."""

import math

import pytest

from alvo import by_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena, inverte e converte os dígitos 1-9 em nomes
    assert by_length([2, 1, 1, 4, 5, 8, 2, 3]) == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_c2_r1():
    # [R1/normal] Array vazio retorna lista vazia
    assert by_length([]) == []


def test_c3_r1():
    # [R1/normal] Números fora do intervalo 1-9 (negativos e maiores que 9) são ignorados
    assert by_length([1, -1, 55]) == ['One']


def test_c4_r1():
    # [R1/fronteira] Limite inferior 1 é incluído e convertido em 'One'
    assert by_length([1]) == ['One']


def test_c5_r1():
    # [R1/fronteira] Limite superior 9 é incluído e convertido em 'Nine'
    assert by_length([9]) == ['Nine']


def test_c6_r1():
    # [R1/fronteira] Valor 0 está fora do intervalo 1-9 e é ignorado
    assert by_length([0]) == []


def test_c7_r1():
    # [R1/fronteira] Valor 10 está fora do intervalo 1-9 e é ignorado
    assert by_length([10]) == []


def test_c8_r1():
    # [R1/normal] Conjunto completo 1 a 9 é ordenado, invertido e convertido corretamente
    assert by_length([1, 2, 3, 4, 5, 6, 7, 8, 9]) == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c9_r1():
    # [R1/normal] Somente valores fora do intervalo resultam em lista vazia
    assert by_length([-5, 0, 10, 100]) == []


def test_c10_r1():
    # [R1/normal] Valores repetidos dentro do intervalo são todos convertidos
    assert by_length([3, 3, 3]) == ['Three', 'Three', 'Three']
