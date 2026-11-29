"""Testes gerados pela condição B2 (agente v2) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o maior índice cujo elemento não é maior que o anterior é 3 (4 > 3)
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: sequência crescente sem violação retorna -1
    assert can_arrange([1, 2, 3]) == -1


def test_c3_r1():
    # [R1/normal] Única quebra no início da lista (índice 1) com restante crescente; o maior índice violador é 1
    assert can_arrange([2, 1, 3, 4]) == 1


def test_c4_r1():
    # [R1/normal] Lista decrescente: todos os elementos a partir do índice 1 são menores que o anterior; o maior índice é o último (len-1)
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_c5_r1():
    # [R1/normal] Múltiplas quebras: o retorno deve ser o MAIOR índice violador, não o primeiro
    assert can_arrange([1, 3, 2, 5, 4, 6]) == 4


def test_c6_r1():
    # [R1/normal] Quebra no final da lista; o maior índice violador é o último
    assert can_arrange([1, 2, 3, 5, 4]) == 4


def test_c7_r1():
    # [R1/normal] Quebra no meio com sequência crescente depois; apenas um violador
    assert can_arrange([1, 5, 2, 6, 7]) == 2


def test_c8_r1():
    # [R1/normal] Valores negativos com ordenação crescente: sem violação, retorna -1
    assert can_arrange([-5, -3, -1, 0, 2]) == -1


def test_c9_r1():
    # [R1/normal] Valores negativos com violação: -2 não é maior que -1 (anterior), índice 2 é o maior violador
    assert can_arrange([-3, -1, -2, 0]) == 2


def test_c10_r1():
    # [R1/normal] Números decimais com violação no índice 2 (0.2 < 0.5)
    assert can_arrange([0.1, 0.5, 0.2, 0.9]) == 2


def test_c11_r1():
    # [R1/normal] Decimais crescentes sem violação
    assert can_arrange([0.1, 0.2, 0.3]) == -1


def test_c12_r1():
    # [R1/normal] Violações em índices não consecutivos; retorna o último violador
    assert can_arrange([10, 9, 20, 15, 30]) == 3


def test_c13_r1():
    # [R1/normal] Violação apenas no último par de elementos
    assert can_arrange([1, 2, 3, 4, 3]) == 4


def test_c14_r1():
    # [R1/normal] Violação apenas no primeiro par de elementos
    assert can_arrange([9, 1, 2, 3]) == 1


def test_c15_r1():
    # [R1/normal] Lista de tamanho 3 com violação no último índice
    assert can_arrange([1, 3, 2]) == 2


def test_c16_r1():
    # [R1/normal] Lista de tamanho 3 totalmente decrescente: maior índice é 2
    assert can_arrange([3, 2, 1]) == 2


def test_c17_r1():
    # [R1/fronteira] Lista de tamanho 2 crescente: não há elemento anterior violador, retorna -1
    assert can_arrange([1, 2]) == -1


def test_c18_r1():
    # [R1/fronteira] Lista de tamanho 2 decrescente: índice 1 é violador
    assert can_arrange([2, 1]) == 1


def test_c19_r1():
    # [R1/fronteira] Lista de tamanho 1: não existe elemento anterior, retorna -1
    assert can_arrange([7]) == -1


def test_c20_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento existe para violar a regra, retorna -1
    assert can_arrange([]) == -1


def test_c21_r1():
    # [R1/fronteira] Limite inferior de posição: violação no índice 1 com sequência de comprimento maior, último violador ainda é 1
    assert can_arrange([5, 4, 6, 7, 8]) == 1


def test_c22_r1():
    # [R1/normal] Lista com um único elemento negativo: retorna -1
    assert can_arrange([-4]) == -1
