"""Testes gerados pela condição B2 (agente v2) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove todos os elementos que ocorrem mais de uma vez, mantendo a ordem
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista sem duplicatas deve ser devolvida inalterada
    assert remove_duplicates([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Todos os elementos iguais: nenhum deles ocorre apenas uma vez, resultado vazio
    assert remove_duplicates([5, 5, 5, 5]) == []


def test_c4_r1():
    # [R1/normal] Elemento único duplicado com outros únicos no meio
    assert remove_duplicates([1, 1, 2, 3]) == [2, 3]


def test_c5_r1():
    # [R1/normal] Duplicata no final da lista, único no início
    assert remove_duplicates([7, 8, 9, 8]) == [7, 9]


def test_c6_r1():
    # [R1/normal] Preservação da ordem de entrada (não ordenação)
    assert remove_duplicates([9, 4, 7, 1, 4]) == [9, 7, 1]


def test_c7_r1():
    # [R1/normal] Remoção de todas as ocorrências, inclusive a primeira de cada duplicata
    assert remove_duplicates([3, 1, 3, 2, 1, 2, 5]) == [5]


def test_c8_r1():
    # [R1/normal] Números negativos tratados como quaisquer outros inteiros
    assert remove_duplicates([-1, -2, -1, 0, 3]) == [-2, 0, 3]


def test_c9_r1():
    # [R1/normal] Mistura de positivos, negativos e zero com duplicatas
    assert remove_duplicates([0, -3, 0, 3, -3, 10]) == [3, 10]


def test_c10_r1():
    # [R1/normal] Duplicatas não consecutivas, padrão alternado
    assert remove_duplicates([1, 2, 1, 2, 3, 4, 3, 5]) == [4, 5]


def test_c11_r1():
    # [R1/normal] Zero como elemento duplicado
    assert remove_duplicates([0, 0, 1]) == [1]


def test_c12_r1():
    # [R1/normal] Valores grandes repetidos e únicos
    assert remove_duplicates([1000000, 2000000, 1000000]) == [2000000]


def test_c13_r1():
    # [R1/fronteira] Lista de um único elemento: ocorre uma vez, deve ser mantido
    assert remove_duplicates([42]) == [42]


def test_c14_r1():
    # [R1/fronteira] Lista vazia: nada a remover, resultado vazio
    assert remove_duplicates([]) == []


def test_c15_r1():
    # [R1/fronteira] Dois elementos iguais: ambos removidos (limite de 'mais de uma vez')
    assert remove_duplicates([6, 6]) == []


def test_c16_r1():
    # [R1/fronteira] Dois elementos diferentes: ambos mantidos (limite inferior do caso sem duplicatas)
    assert remove_duplicates([6, 7]) == [6, 7]


def test_c17_r1():
    # [R1/fronteira] Elemento ocorrendo exatamente duas vezes é removido; elemento que ocorre uma vez é mantido
    assert remove_duplicates([2, 2, 3]) == [3]


def test_c18_r1():
    # [R1/fronteira] Elemento ocorrendo exatamente três vezes é removido
    assert remove_duplicates([4, 4, 4, 9]) == [9]


def test_c19_r1():
    # [R1/fronteira] Primeiro e último elementos distintos repetidos no meio mantidos apenas os únicos
    assert remove_duplicates([1, 5, 5, 1]) == []


def test_c20_r1():
    # [R1/normal] Lista longa com padrão de repetição e único ao final
    assert remove_duplicates([1, 2, 3, 1, 2, 3, 1, 2, 3, 4]) == [4]


def test_c21_r1():
    # [R1/invalida] Entrada não é lista de inteiros (string) — comportamento não definido pelas regras
    with pytest.raises(TypeError):
        remove_duplicates('abc')
