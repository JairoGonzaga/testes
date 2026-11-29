"""Testes gerados pela condição B2 (agente v2) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: elementos duplicados removidos e ordenados
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/normal] Lista já única e ordenada permanece igual
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Lista única fora de ordem é devolvida ordenada
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_c4_r1():
    # [R1/normal] Todos os elementos iguais resultam em um único elemento
    assert unique([7, 7, 7, 7]) == [7]


def test_c5_r1():
    # [R1/normal] Duplicatas em ordem decrescente são removidas e ordenadas
    assert unique([9, 9, 4, 4, 1, 1]) == [1, 4, 9]


def test_c6_r1():
    # [R1/normal] Lista com um único elemento retorna esse elemento
    assert unique([42]) == [42]


def test_c7_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert unique([]) == []


def test_c8_r1():
    # [R1/normal] Números negativos são ordenados corretamente e sem duplicatas
    assert unique([-3, -1, -3, 0, -1, 2]) == [-3, -1, 0, 2]


def test_c9_r1():
    # [R1/normal] Zero e valores mistos positivos/negativos
    assert unique([0, 0, -5, 5, 0]) == [-5, 0, 5]


def test_c10_r1():
    # [R1/normal] Strings duplicadas são removidas e ordenadas lexicograficamente
    assert unique(['pear', 'apple', 'pear', 'banana', 'apple']) == ['apple', 'banana', 'pear']


def test_c11_r1():
    # [R1/normal] Floats duplicados são removidos e ordenados
    assert unique([2.5, 1.5, 2.5, 0.5]) == [0.5, 1.5, 2.5]


def test_c12_r1():
    # [R1/normal] Duplicatas em posições inicial e final são removidas
    assert unique([1, 2, 3, 1]) == [1, 2, 3]


def test_c13_r1():
    # [R1/normal] Lista de dois elementos iguais resulta em um elemento
    assert unique([10, 10]) == [10]


def test_c14_r1():
    # [R1/normal] Lista de dois elementos distintos fora de ordem é ordenada
    assert unique([8, 4]) == [4, 8]


def test_c15_r1():
    # [R1/normal] Valor grande (123) é posicionado após menores, conforme ordenação numérica
    assert unique([100, 20, 100, 3]) == [3, 20, 100]


def test_c16_r1():
    # [R1/fronteira] Lista com exatamente dois valores distintos já ordenados
    assert unique([1, 2]) == [1, 2]


def test_c17_r1():
    # [R1/fronteira] Lista com muitas duplicatas de um único valor e um distinto
    assert unique([0, 0, 0, 0, 0, 0, 1]) == [0, 1]


def test_c18_r1():
    # [R1/fronteira] Inteiro muito grande é tratado como qualquer outro valor
    assert unique([10**30, 1, 10**30]) == [1, 10**30]


def test_c19_r1():
    # [R1/fronteira] Zero e negativo distintos são mantidos e ordenados
    assert unique([0, -1, 0, -1]) == [-1, 0]


def test_c20_r1():
    # [R1/fronteira] Lista longa com muitas repetições reduz ao conjunto ordenado
    assert unique([5, 4, 3, 2, 1, 5, 4, 3, 2, 1, 0]) == [0, 1, 2, 3, 4, 5]


def test_c21_r1():
    # [R1/fronteira] Lista com apenas um elemento repetido duas vezes (limite inferior de duplicata)
    assert unique([-1, -1]) == [-1]


def test_c22_r1():
    # [R1/invalida] Argumento que não é lista (inteiro) deve gerar erro ao tentar iterar
    with pytest.raises(TypeError):
        unique(5)
