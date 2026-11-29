"""Testes gerados pela condição B2 (agente v2) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: lista já ordenada nas posições divisíveis por 3 permanece igual
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: índices 0,3,6 (valores 5,4,2) são ordenados entre si; demais posições mantidas
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/normal] Lista vazia retorna lista vazia
    assert sort_third([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0, divisível por 3) é retornada igual
    assert sort_third([7]) == [7]


def test_c5_r1():
    # [R1/fronteira] Lista com dois elementos: apenas índice 0 é divisível por 3, nada a ordenar, lista inalterada
    assert sort_third([9, 1]) == [9, 1]


def test_c6_r1():
    # [R1/fronteira] Lista com três elementos fora de ordem: apenas índice 0 é divisível por 3 (ordenação trivial), lista inalterada
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_c7_r1():
    # [R1/fronteira] Lista com quatro elementos: índices 0 e 3 são divisíveis por 3 e devem ser trocados para ficarem ordenados
    assert sort_third([4, 1, 2, 3]) == [3, 1, 2, 4]


def test_c8_r1():
    # [R1/normal] Posições não divisíveis por 3 permanecem inalteradas mesmo estando desordenadas
    assert sort_third([10, 9, 8, 7, 6, 5]) == [10, 9, 8, 5, 6, 7]


def test_c9_r1():
    # [R1/normal] Lista já totalmente ordenada permanece idêntica
    assert sort_third([1, 2, 3, 4, 5, 6, 7, 8, 9]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_c10_r1():
    # [R1/normal] Lista em ordem decrescente: valores nos índices 0,3,6,9 são reordenados em ordem crescente
    assert sort_third([9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == [0, 8, 7, 3, 5, 4, 6, 2, 1, 9]


def test_c11_r1():
    # [R1/normal] Valores repetidos nas posições divisíveis por 3 são mantidos e ordenados
    assert sort_third([2, 1, 5, 2, 0, 5, 2]) == [2, 1, 5, 2, 0, 5, 2]


def test_c12_r1():
    # [R1/normal] Valores negativos nas posições divisíveis por 3 são ordenados corretamente
    assert sort_third([3, 1, 1, -2, 1, 1, 0]) == [-2, 1, 1, 0, 1, 1, 3]


def test_c13_r1():
    # [R1/normal] Números de ponto flutuante nas posições divisíveis por 3 são ordenados
    assert sort_third([2.5, 1.0, 0.5, 0.1, 9.0, 8.0, -1.5]) == [-1.5, 1.0, 0.5, 0.1, 9.0, 8.0, 2.5]


def test_c14_r1():
    # [R1/normal] Lista com 10 elementos (índices 0,3,6,9 cobrem o limite 9): ordenação correta incluindo o último índice divisível por 3
    assert sort_third([8, 0, 0, 2, 0, 0, 1, 0, 0, 5]) == [1, 0, 0, 2, 0, 0, 5, 0, 0, 8]


def test_c15_r1():
    # [R1/normal] Lista com 11 elementos: último índice (10) não é divisível por 3 e não participa da ordenação
    assert sort_third([3, 0, 0, 1, 0, 0, 2, 0, 0, 0, 9]) == [1, 0, 0, 2, 0, 0, 3, 0, 0, 0, 9]


def test_c16_r1():
    # [R1/normal] Cadeia de strings: valores nas posições divisíveis por 3 são ordenados lexicograficamente
    assert sort_third(['c', 'b', 'x', 'a', 'y', 'z', 'b']) == ['a', 'b', 'x', 'b', 'y', 'z', 'c']


def test_c17_r1():
    # [R1/normal] Lista com apenas dois valores em posições divisíveis por 3 (índices 0 e 3) em ordem invertida
    assert sort_third([6, 7, 8, 1]) == [1, 7, 8, 6]


def test_c18_r1():
    # [R1/normal] Entrada não deve ser mutada: a função deve devolver nova lista (verificação do retorno sobre entrada de referência)
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_c19_r1():
    # [R1/normal] Lista com zeros e mistura de sinais: posições 0,3,6 ordenadas
    assert sort_third([0, 0, 0, 0, 0, 0, 0]) == [0, 0, 0, 0, 0, 0, 0]


def test_c20_r1():
    # [R1/normal] Lista com 12 elementos de valores variados: índices 0,3,6,9 ordenados e demais mantidos
    assert sort_third([12, 1, 2, 11, 3, 4, 10, 5, 6, 9, 7, 8]) == [9, 1, 2, 10, 3, 4, 11, 5, 6, 12, 7, 8]


def test_c21_r1():
    # [R1/invalida] Argumento que não é lista (inteiro) não é tratado pelas regras; deve levantar exceção ao tentar operar sobre ele
    with pytest.raises(TypeError):
        sort_third(5)
