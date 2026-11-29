"""Testes gerados pela condição B2 (agente v2) para hef037_sort_even."""

import math

import pytest

from alvo import sort_even


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: lista de 3 elementos permanece igual, pois os pares (índices 0 e 2) já estão ordenados
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: índices pares [5,3] são ordenados para [3,5]; ímpares 6 e 4 permanecem
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_c3_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert sort_even([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento (índice par 0) é devolvida inalterada
    assert sort_even([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: índice ímpar 1 não é alterado, índice par 0 mantém o próprio valor
    assert sort_even([9, 4]) == [9, 4]


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos fora de ordem: apenas o índice par 0 existe como par, portanto nada muda para [4, 9]
    assert sort_even([4, 9]) == [4, 9]


def test_c7_r1():
    # [R1/normal] Lista de 2 elementos onde o par é o único valor a ordenar: nada a trocar, retorno idêntico
    assert sort_even([1, 0]) == [1, 0]


def test_c8_r1():
    # [R1/normal] Lista ordenada crescente inteira permanece igual
    assert sort_even([1, 2, 3, 4, 5, 6]) == [1, 2, 3, 4, 5, 6]


def test_c9_r1():
    # [R1/normal] Lista em ordem decrescente: pares [6,4,2] viram [2,4,6], ímpares 5,3,1 mantidos
    assert sort_even([6, 5, 4, 3, 2, 1]) == [2, 5, 4, 3, 6, 1]


def test_c10_r1():
    # [R1/normal] Valores repetidos nos índices pares são ordenados mantendo a multiplicidade
    assert sort_even([3, 1, 3, 1, 2]) == [2, 1, 3, 1, 3]


def test_c11_r1():
    # [R1/normal] Índices ímpares permanecem exatamente nas mesmas posições com valores idênticos
    assert sort_even([10, 99, 5, 88, 1, 77, 3]) == [1, 99, 3, 88, 5, 77, 10]


def test_c12_r1():
    # [R1/normal] Valores negativos nos índices pares são ordenados corretamente
    assert sort_even([-1, 5, -7, 2, 0, 8]) == [-7, 5, -1, 2, 0, 8]


def test_c13_r1():
    # [R1/normal] Zeros e negativos misturados nos pares são ordenados
    assert sort_even([0, -3, -2, 4, 5, 0]) == [-2, -3, 0, 4, 5, 0]


def test_c14_r1():
    # [R1/normal] Todos os elementos iguais permanecem iguais após ordenação
    assert sort_even([4, 4, 4, 4]) == [4, 4, 4, 4]


def test_c15_r1():
    # [R1/normal] Lista de comprimento ímpar com pares totalmente invertidos (índices 0,2,4 = 9,7,5)
    assert sort_even([9, 1, 7, 2, 5]) == [5, 1, 7, 2, 9]


def test_c16_r1():
    # [R1/normal] Lista de comprimento par com pares fora de ordem (índices 0,2,4,6)
    assert sort_even([8, 1, 6, 2, 4, 3, 2, 9]) == [2, 1, 4, 2, 6, 3, 8, 9]


def test_c17_r1():
    # [R1/normal] Strings nos índices pares são ordenadas lexicograficamente, ímpares preservados
    assert sort_even(['c', 'x', 'a', 'y', 'b']) == ['a', 'x', 'b', 'y', 'c']


def test_c18_r1():
    # [R1/normal] Entrada não é modificada in-place quando retornada como nova lista (valor retornado é o resultado esperado)
    assert sort_even([2, 1, 0, 3]) == [0, 1, 2, 3]


def test_c19_r1():
    # [R1/normal] Floats nos índices pares são ordenados, ímpares preservados
    assert sort_even([2.5, 1.0, 0.5, 3.0]) == [0.5, 1.0, 2.5, 3.0]


def test_c20_r1():
    # [R1/normal] Lista longa com pares alternados, verificando posições ímpares intactas
    assert sort_even([5, 0, 4, 0, 3, 0, 2, 0, 1, 0]) == [1, 0, 2, 0, 3, 0, 4, 0, 5, 0]


def test_c21_r1():
    # [R1/invalida] Entrada None não é uma lista válida; a função deve rejeitá-la
    with pytest.raises(TypeError):
        sort_even(None)
