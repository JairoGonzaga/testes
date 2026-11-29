"""Testes gerados pela condição B2 (agente v2) para hef105_by_length."""

import math

import pytest

from alvo import by_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena, inverte e converte dígitos 1-9 para nomes
    assert by_length([2, 1, 1, 4, 5, 8, 2, 3]) == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_c2_r1():
    # [R1/normal] Array vazio retorna lista vazia
    assert by_length([]) == []


def test_c3_r1():
    # [R1/normal] Números estranhos (negativos e maiores que 9) são ignorados
    assert by_length([1, -1, 55]) == ['One']


def test_c4_r1():
    # [R1/normal] Apenas um elemento válido dentro do intervalo
    assert by_length([5]) == ['Five']


def test_c5_r1():
    # [R1/normal] Array composto apenas por números fora do intervalo resulta em lista vazia
    assert by_length([0, -5, 10, 100]) == []


def test_c6_r1():
    # [R1/normal] Todos os dígitos de 1 a 9 em ordem decrescente são ordenados, invertidos e convertidos
    assert by_length([9, 8, 7, 6, 5, 4, 3, 2, 1]) == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c7_r1():
    # [R1/normal] Todos os dígitos de 1 a 9 em ordem crescente
    assert by_length([1, 2, 3, 4, 5, 6, 7, 8, 9]) == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c8_r1():
    # [R1/normal] Valores repetidos são preservados na contagem
    assert by_length([3, 3, 3]) == ['Three', 'Three', 'Three']


def test_c9_r1():
    # [R1/normal] Ordenação ocorre antes da inversão: entrada desordenada
    assert by_length([7, 2, 9]) == ['Nine', 'Seven', 'Two']


def test_c10_r1():
    # [R1/normal] Mistura de válidos e inválidos, filtrando os inválidos antes da conversão
    assert by_length([4, 0, 10, 1, -3, 9]) == ['Nine', 'Four', 'One']


def test_c11_r1():
    # [R1/fronteira] Limite inferior: o valor 1 é incluído
    assert by_length([1]) == ['One']


def test_c12_r1():
    # [R1/fronteira] Abaixo do limite inferior: o valor 0 é ignorado
    assert by_length([0]) == []


def test_c13_r1():
    # [R1/fronteira] Limite superior: o valor 9 é incluído
    assert by_length([9]) == ['Nine']


def test_c14_r1():
    # [R1/fronteira] Acima do limite superior: o valor 10 é ignorado
    assert by_length([10]) == []


def test_c15_r1():
    # [R1/fronteira] Par de limites 0, 1, 9 e 10: apenas 1 e 9 são mantidos
    assert by_length([0, 1, 9, 10]) == ['Nine', 'One']


def test_c16_r1():
    # [R1/fronteira] Valores negativos próximos ao zero são ignorados
    assert by_length([-1, -2]) == []


def test_c17_r1():
    # [R1/normal] Grande quantidade de elementos repetidos com inversão correta
    assert by_length([1, 1, 1, 1, 2, 2, 2, 3]) == ['Three', 'Two', 'Two', 'Two', 'One', 'One', 'One', 'One']


def test_c18_r1():
    # [R1/normal] Valores grandes fora do intervalo misturados com válidos
    assert by_length([100, 5, 1000, 2]) == ['Five', 'Two']


def test_c19_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros
    with pytest.raises(TypeError):
        by_length(None)


def test_c20_r1():
    # [R1/invalida] Entrada de tipo não iterável (inteiro) não é um array
    with pytest.raises(TypeError):
        by_length(5)
