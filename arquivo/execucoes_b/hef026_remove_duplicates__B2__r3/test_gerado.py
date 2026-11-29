"""Testes gerados pela condição B2 (agente v2) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove todos os elementos que ocorrem mais de uma vez, mantendo a ordem
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista sem duplicatas é devolvida inalterada
    assert remove_duplicates([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Todos os elementos são duplicados: resultado vazio
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_c4_r1():
    # [R1/normal] Elemento que ocorre três vezes é removido por completo
    assert remove_duplicates([5, 5, 5]) == []


def test_c5_r1():
    # [R1/normal] Elemento que ocorre três vezes é removido, mantendo os únicos
    assert remove_duplicates([7, 1, 7, 2, 7]) == [1, 2]


def test_c6_r1():
    # [R1/normal] Ordem de aparecimento dos elementos únicos é preservada (não ordenada)
    assert remove_duplicates([9, 4, 6, 1, 4, 9, 2]) == [6, 1, 2]


def test_c7_r1():
    # [R1/normal] Duplicatas não consecutivas são removidas
    assert remove_duplicates([1, 2, 1, 3, 2, 4]) == [3, 4]


def test_c8_r1():
    # [R1/normal] Duplicatas consecutivas são removidas
    assert remove_duplicates([1, 1, 2, 3, 3, 4]) == [2, 4]


def test_c9_r1():
    # [R1/normal] Lista com um único elemento é devolvida inalterada
    assert remove_duplicates([42]) == [42]


def test_c10_r1():
    # [R1/normal] Números negativos e zero são tratados como quaisquer inteiros
    assert remove_duplicates([0, -1, -1, 0, 3]) == [3]


def test_c11_r1():
    # [R1/normal] Inteiros grandes são comparados corretamente como iguais ou diferentes
    assert remove_duplicates([10**30, 2, 10**30, 3]) == [2, 3]


def test_c12_r1():
    # [R1/normal] Lista de duplicatas alternadas mantém apenas o único na ordem original
    assert remove_duplicates([2, 3, 2, 3, 4, 5, 4, 6]) == [5, 6]


def test_c13_r1():
    # [R1/normal] Entrada não é modificada: a função devolve nova lista com o resultado
    assert remove_duplicates([1, 2, 2]) == [1]


def test_c14_r1():
    # [R1/fronteira] Lista vazia devolve lista vazia (limite inferior de tamanho)
    assert remove_duplicates([]) == []


def test_c15_r1():
    # [R1/fronteira] Dois elementos iguais: ambos são removidos (limite de ocorrência 'mais de uma vez')
    assert remove_duplicates([3, 3]) == []


def test_c16_r1():
    # [R1/fronteira] Dois elementos distintos: ambos são mantidos (limite de ocorrência única)
    assert remove_duplicates([3, 4]) == [3, 4]


def test_c17_r1():
    # [R1/fronteira] Elemento que aparece exatamente duas vezes é removido, vizinho único é mantido
    assert remove_duplicates([1, 2, 2]) == [1]


def test_c18_r1():
    # [R1/fronteira] Par de duplicatas no início e no fim da lista é removido
    assert remove_duplicates([1, 2, 3, 1]) == [2, 3]


def test_c19_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros
    with pytest.raises(TypeError):
        remove_duplicates(None)


def test_c20_r1():
    # [R1/invalida] Entrada com um valor não inteiro (string) não é lista de inteiros
    with pytest.raises(TypeError):
        remove_duplicates([1, 'a', 2])
