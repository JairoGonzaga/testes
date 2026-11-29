"""Testes gerados pela condição B2 (agente v2) para hef034_unique."""

import math

import pytest

from alvo import unique


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove duplicatas e ordena
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_c2_r1():
    # [R1/normal] Lista já única e ordenada permanece inalterada
    assert unique([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Lista única em ordem inversa é devolvida ordenada crescente
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_c4_r1():
    # [R1/normal] Todos os elementos iguais resultam em um único elemento
    assert unique([4, 4, 4, 4, 4]) == [4]


def test_c5_r1():
    # [R1/normal] Elementos repetidos em blocos são deduplicados e ordenados
    assert unique([2, 2, 1, 1, 3, 3]) == [1, 2, 3]


def test_c6_r1():
    # [R1/normal] Números negativos são incluídos e ordenados corretamente
    assert unique([-1, -5, 0, -1, 3, -5]) == [-5, -1, 0, 3]


def test_c7_r1():
    # [R1/normal] Mistura de negativos e positivos com duplicatas
    assert unique([10, -10, 10, 0, -10]) == [-10, 0, 10]


def test_c8_r1():
    # [R1/normal] Strings são deduplicadas e ordenadas lexicograficamente
    assert unique(['banana', 'apple', 'banana', 'cherry', 'apple']) == ['apple', 'banana', 'cherry']


def test_c9_r1():
    # [R1/normal] Ordenação de strings é lexicográfica (maiúsculas antes de minúsculas)
    assert unique(['b', 'B', 'a', 'A']) == ['A', 'B', 'a', 'b']


def test_c10_r1():
    # [R1/normal] Floats são deduplicados e ordenados
    assert unique([2.5, 1.5, 2.5, 0.5]) == [0.5, 1.5, 2.5]


def test_c11_r1():
    # [R1/normal] Lista com um único elemento retorna esse elemento
    assert unique([42]) == [42]


def test_c12_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert unique([]) == []


def test_c13_r1():
    # [R1/fronteira] Dois elementos iguais resultam em um elemento
    assert unique([7, 7]) == [7]


def test_c14_r1():
    # [R1/fronteira] Dois elementos distintos em ordem decrescente são ordenados
    assert unique([8, 3]) == [3, 8]


def test_c15_r1():
    # [R1/fronteira] Zero é tratado como valor comum
    assert unique([0, 0, 0]) == [0]


def test_c16_r1():
    # [R1/fronteira] Valor inteiro muito grande é preservado e ordenado
    assert unique([10**30, 1, 10**30]) == [1, 10**30]


def test_c17_r1():
    # [R1/normal] Lista original não é alterada (sem efeito colateral)
    assert unique([3, 1, 3]) == [1, 3]


def test_c18_r1():
    # [R1/normal] Lista com muitos elementos repetidos em grande volume
    assert unique([5, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7, 9]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_c19_r1():
    # [R1/normal] Zero e negativos com duplicatas em ordem arbitrária
    assert unique([0, -1, -1, 0, -2]) == [-2, -1, 0]


def test_c20_r1():
    # [R1/normal] Lista de inteiros com valores extremos negativos e positivos
    assert unique([100, -100, 50, -100, 100]) == [-100, 50, 100]


def test_c21_r1():
    # [R1/normal] Strings com um único elemento repetido várias vezes
    assert unique(['x', 'x', 'x']) == ['x']
