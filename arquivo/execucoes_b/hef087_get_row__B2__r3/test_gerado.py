"""Testes gerados pela condição B2 (agente v2) para hef087_get_row."""

import math

import pytest

from alvo import get_row


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: matriz 3 linhas com x=1; coordenadas ordenadas por linha asc e coluna desc
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [[0, 0], [1, 4], [1, 0], [2, 5], [2, 0]]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: lista vazia retorna lista vazia
    assert get_row([], 1) == []


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: linhas vazias são ignoradas e coordenada (2,2) é encontrada
    assert get_row([[], [1], [1, 2, 3]], 3) == [[2, 2]]


def test_c4_r1():
    # [R1/normal] x não existe em nenhuma linha: retorna lista vazia
    assert get_row([[1, 2], [3, 4]], 9) == []


def test_c5_r1():
    # [R1/normal] Uma única ocorrência de x na matriz
    assert get_row([[5, 6, 7]], 6) == [[0, 1]]


def test_c6_r1():
    # [R1/normal] x aparece em todas as células de uma única linha: colunas em ordem decrescente
    assert get_row([[2, 2, 2, 2]], 2) == [[0, 3], [0, 2], [0, 1], [0, 0]]


def test_c7_r1():
    # [R1/normal] Ordenação por linha ascendente com ocorrências em várias linhas
    assert get_row([[0, 1], [1, 0], [0, 1]], 1) == [[0, 1], [1, 1], [2, 1]]


def test_c8_r1():
    # [R1/normal] Ordenação de colunas descendente dentro de uma linha com várias ocorrências espalhadas
    assert get_row([[1, 9, 1, 9, 1]], 1) == [[0, 4], [0, 2], [0, 0]]


def test_c9_r1():
    # [R1/normal] Linhas de tamanhos diferentes com x em diferentes posições
    assert get_row([[1], [0, 0, 1, 0], [0, 1]], 1) == [[0, 0], [1, 2], [2, 1]]


def test_c10_r1():
    # [R1/normal] Matriz composta apenas por linhas vazias retorna lista vazia
    assert get_row([[], [], []], 1) == []


def test_c11_r1():
    # [R1/normal] Valor x negativo encontrado na matriz
    assert get_row([[-1, 2], [3, -1]], -1) == [[1, 1], [0, 0]]


def test_c12_r1():
    # [R1/normal] x igual a zero encontrado em posições variadas
    assert get_row([[0, 1, 0], [1, 0]], 0) == [[0, 2], [0, 0], [1, 1]]


def test_c13_r1():
    # [R1/normal] Lista de uma linha contendo só o valor x
    assert get_row([[7]], 7) == [[0, 0]]


def test_c14_r1():
    # [R1/fronteira] Valor x presente apenas na última célula da última linha
    assert get_row([[1, 2], [3, 4]], 4) == [[1, 1]]


def test_c15_r1():
    # [R1/fronteira] Valor x presente apenas na primeira célula da primeira linha
    assert get_row([[8, 2], [3, 4]], 8) == [[0, 0]]


def test_c16_r1():
    # [R1/fronteira] Matriz contendo somente uma linha vazia e nenhum valor
    assert get_row([[]], 1) == []


def test_c17_r1():
    # [R1/fronteira] Lista com uma única linha de um único elemento não correspondente a x
    assert get_row([[2]], 1) == []


def test_c18_r1():
    # [R1/fronteira] Ocorrências de x na primeira coluna de todas as linhas, ordenadas por linha
    assert get_row([[3, 0], [3, 0], [3, 0]], 3) == [[0, 0], [1, 0], [2, 0]]


def test_c19_r1():
    # [R1/normal] Valores float iguais a x são comparados por igualdade numérica
    assert get_row([[1.5, 2.0], [2.0, 1.5]], 2.0) == [[1, 0], [0, 1]]


def test_c20_r1():
    # [R1/normal] Matriz grande com x repetido em todas as linhas, verifica ordenação completa
    assert get_row([[4, 4, 1], [1, 4], [4]], 4) == [[0, 1], [0, 0], [1, 1], [2, 0]]


def test_c21_r1():
    # [R1/normal] Sequência com x em linhas intercaladas com linhas vazias
    assert get_row([[], [5], [], [5, 5]], 5) == [[1, 0], [3, 1], [3, 0]]


def test_c22_r1():
    # [R1/invalida] lst não é lista (entrada inválida); comportamento de erro não definido nas regras, verifica apenas que não retorna sucesso silencioso com tipo inválido
    with pytest.raises(TypeError):
        get_row(None, 1)
