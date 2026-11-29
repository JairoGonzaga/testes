"""Testes gerados pela condição B (agente) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove os elementos que ocorrem mais de uma vez, mantendo a ordem original
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista sem nenhuma duplicata deve ser devolvida inalterada
    assert remove_duplicates([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Todos os elementos duplicados são removidos, pois cada valor ocorre mais de uma vez
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_c4_r1():
    # [R1/normal] Um elemento que ocorre três vezes é removido por completo, não apenas as repetições extras
    assert remove_duplicates([5, 7, 5, 8, 5]) == [7, 8]


def test_c5_r1():
    # [R1/normal] A ordem dos elementos restantes deve ser preservada conforme a entrada, mesmo fora de ordem crescente
    assert remove_duplicates([9, 4, 6, 4, 1, 9, 3]) == [6, 1, 3]


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui elementos a remover e deve devolver lista vazia
    assert remove_duplicates([]) == []


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento: ele ocorre apenas uma vez, portanto é mantido
    assert remove_duplicates([42]) == [42]


def test_c8_r1():
    # [R1/fronteira] Duas ocorrências do mesmo valor, na fronteira de 'mais de uma vez', devem ser ambas removidas
    assert remove_duplicates([3, 3]) == []


def test_c9_r1():
    # [R1/fronteira] Valores negativos e zero são inteiros válidos e tratados como quaisquer outros na contagem de ocorrências
    assert remove_duplicates([0, -1, 0, -1, 2]) == [2]


def test_c10_r1():
    # [R1/fronteira] Inteiros muito grandes são tratados como valores comuns na contagem de duplicatas
    assert remove_duplicates([10**30, 1, 10**30]) == [1]
