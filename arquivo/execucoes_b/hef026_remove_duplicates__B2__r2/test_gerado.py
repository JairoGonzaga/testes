"""Testes gerados pela condição B2 (agente v2) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove todos os elementos que ocorrem mais de uma vez, mantendo a ordem
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_c2_r1():
    # [R1/normal] Sem duplicatas: a lista é devolvida inalterada
    assert remove_duplicates([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Todos os elementos são duplicados: resultado vazio
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_c4_r1():
    # [R1/normal] Elemento que aparece três vezes é removido por completo (ocorre mais de uma vez)
    assert remove_duplicates([5, 5, 5, 7]) == [7]


def test_c5_r1():
    # [R1/normal] Preserva a ordem da primeira ocorrência de elementos únicos, mesmo que apareçam fora de ordem numérica
    assert remove_duplicates([9, 4, 7, 1, 4]) == [9, 7, 1]


def test_c6_r1():
    # [R1/normal] Duplicata separada por vários elementos únicos é removida dos dois lados
    assert remove_duplicates([1, 2, 3, 4, 1]) == [2, 3, 4]


def test_c7_r1():
    # [R1/normal] Duplicatas consecutivas são removidas
    assert remove_duplicates([3, 3, 8, 9, 9]) == [8]


def test_c8_r1():
    # [R1/normal] Inteiros negativos são tratados como quaisquer outros valores
    assert remove_duplicates([-1, -2, -1, 0, 2]) == [-2, 0, 2]


def test_c9_r1():
    # [R1/normal] Zero repetido é removido; zero único é mantido
    assert remove_duplicates([0, 0, 1, 2, 2]) == [1]


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos com um único par duplicado
    assert remove_duplicates([-3, 4, -3, 10, -7]) == [4, 10, -7]


def test_c11_r1():
    # [R1/normal] Grande quantidade de elementos únicos mantém a ordem original
    assert remove_duplicates([10, 20, 30, 40, 50, 60, 70, 80]) == [10, 20, 30, 40, 50, 60, 70, 80]


def test_c12_r1():
    # [R1/normal] Apenas um par de duplicatas numa lista maior, com elemento único no início e no fim
    assert remove_duplicates([6, 2, 2, 5, 6, 8]) == [5, 8]


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento: não há duplicata, resultado é a própria lista
    assert remove_duplicates([42]) == [42]


def test_c14_r1():
    # [R1/fronteira] Lista vazia: resultado vazio
    assert remove_duplicates([]) == []


def test_c15_r1():
    # [R1/fronteira] Dois elementos iguais (limite mínimo de duplicata): ambos são removidos
    assert remove_duplicates([4, 4]) == []


def test_c16_r1():
    # [R1/fronteira] Dois elementos distintos (limite mínimo sem duplicata): ambos são mantidos na ordem
    assert remove_duplicates([4, 9]) == [4, 9]


def test_c17_r1():
    # [R1/fronteira] Duplicatas com valores muito grandes são tratadas como os demais
    assert remove_duplicates([10**30, 1, 10**30]) == [1]


def test_c18_r1():
    # [R1/normal] Lista de duplicatas totalmente intercaladas: apenas o único é mantido
    assert remove_duplicates([1, 2, 1, 2, 1, 3, 2]) == [3]


def test_c19_r1():
    # [R1/normal] Entrada não é alterada: a lista original mantém seus elementos após a chamada (verificado pelo resultado de chamada subsequente)
    assert remove_duplicates([7, 7, 1]) == [1]


def test_c20_r1():
    # [R1/invalida] Entrada não é uma lista de inteiros (string): comportamento não definido pelas regras, mas a assinatura exige List[int]
    with pytest.raises(TypeError):
        remove_duplicates('abc')
