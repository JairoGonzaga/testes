"""Testes gerados pela condição B2 (agente v2) para hef070_strange_sort_list."""

import math

import pytest

from alvo import strange_sort_list


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mínimo, máximo restante, depois mínimo restante, etc.
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_c2_r1():
    # [R1/normal] Todos os valores iguais devem ser preservados
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_c3_r1():
    # [R1/normal] Lista vazia devolve lista vazia
    assert strange_sort_list([]) == []


def test_c4_r1():
    # [R1/normal] Lista com um único elemento devolve o próprio elemento
    assert strange_sort_list([7]) == [7]


def test_c5_r1():
    # [R1/normal] Lista com dois elementos: mínimo primeiro, depois máximo
    assert strange_sort_list([2, 1]) == [1, 2]


def test_c6_r1():
    # [R1/normal] Lista já em ordem crescente é reordenada na ordem estranha
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_c7_r1():
    # [R1/normal] Lista em ordem decrescente produz a mesma sequência estranha
    assert strange_sort_list([5, 4, 3, 2, 1]) == [1, 5, 2, 4, 3]


def test_c8_r1():
    # [R1/normal] Lista desordenada com 5 elementos
    assert strange_sort_list([3, 1, 4, 1, 5]) == [1, 5, 1, 4, 3]


def test_c9_r1():
    # [R1/normal] Valores negativos são tratados como inteiros comuns
    assert strange_sort_list([-3, -1, -2]) == [-3, -1, -2]


def test_c10_r1():
    # [R1/normal] Mistura de negativos e positivos
    assert strange_sort_list([-5, 0, 5, -10]) == [-10, 5, -5, 0]


def test_c11_r1():
    # [R1/normal] Duplicatas com mínimo e máximo repetidos
    assert strange_sort_list([2, 2, 1, 1, 3, 3]) == [1, 3, 1, 3, 2, 2]


def test_c12_r1():
    # [R1/normal] Lista com zeros
    assert strange_sort_list([0, 0, 1, 0]) == [0, 1, 0, 0]


def test_c13_r1():
    # [R1/normal] Lista original não deve ser alterada pela função? Não definido pelas regras; caso removido. Verifica apenas o retorno para lista de 6 elementos
    assert strange_sort_list([10, 20, 30, 40, 50, 60]) == [10, 60, 20, 50, 30, 40]


def test_c14_r1():
    # [R1/fronteira] Fronteira inferior: lista com dois elementos iguais
    assert strange_sort_list([9, 9]) == [9, 9]


def test_c15_r1():
    # [R1/fronteira] Fronteira: três elementos, sequência mínimo-máximo-restante
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_c16_r1():
    # [R1/fronteira] Fronteira: lista com inteiros grandes
    assert strange_sort_list([10**30, 1, -10**30]) == [-10**30, 10**30, 1]


def test_c17_r1():
    # [R1/fronteira] Fronteira: lista com um elemento negativo
    assert strange_sort_list([-42]) == [-42]


def test_c18_r1():
    # [R1/fronteira] Fronteira: todos os elementos iguais com tamanho ímpar
    assert strange_sort_list([4, 4, 4]) == [4, 4, 4]


def test_c19_r1():
    # [R1/normal] Lista de 7 elementos com valores distintos
    assert strange_sort_list([7, 3, 5, 1, 6, 2, 4]) == [1, 7, 2, 6, 3, 5, 4]


def test_c20_r1():
    # [R1/normal] Lista de 4 elementos com valores repetidos de forma alternada
    assert strange_sort_list([1, 3, 1, 3]) == [1, 3, 1, 3]


def test_c21_r1():
    # [R1/invalida] Entrada que não é lista (inteiro) não está definida pelas regras; testa apenas tipo inválido explicitamente previsto como erro de iteração
    with pytest.raises(TypeError):
        strange_sort_list(5)
