"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: último elemento fora de ordem na posição 3
    r = can_arrange([1, 2, 4, 3, 5])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Lista estritamente crescente: nenhum elemento menor que o anterior, retorna -1
    r = can_arrange([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente: todos os elementos a partir do segundo violam a ordem; deve retornar o maior índice
    r = can_arrange([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] Única quebra no início da lista
    r = can_arrange([3, 1, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Quebra no final da lista (último elemento menor que o anterior)
    r = can_arrange([1, 2, 3, 0])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Múltiplas quebras: deve retornar o maior índice, não o primeiro
    r = can_arrange([1, 3, 2, 5, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/normal] Lista com números negativos sem quebra
    r = can_arrange([-5, -3, -1, 0])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c8_r1():
    # [R1/normal] Lista com números negativos e quebra
    r = can_arrange([-5, -1, -3, 0])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c9_r1():
    # [R1/normal] Lista com números de valores mistos e quebra no meio
    r = can_arrange([10, 20, 15, 30, 40])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Quebra apenas no penúltimo par, lista longa crescente antes
    r = can_arrange([1, 2, 3, 4, 5, 6, 5, 7])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c11_r1():
    # [R1/fronteira] Lista com dois elementos em ordem crescente: sem quebra, retorna -1
    r = can_arrange([1, 2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos em ordem decrescente: quebra no índice 1
    r = can_arrange([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento: não há elemento anterior, retorna -1
    r = can_arrange([7])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c14_r1():
    # [R1/fronteira] Lista vazia: não há elementos, retorna -1
    r = can_arrange([])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/fronteira] Quebra no segundo elemento, seguida de lista crescente
    r = can_arrange([5, 3, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Diferença mínima entre elementos consecutivos com quebra (valores adjacentes)
    r = can_arrange([1, 3, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Quebra com zero como elemento anterior e valor negativo logo após
    r = can_arrange([0, -1, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Lista sem quebra com valores negativos e positivos crescentes, de tamanho três
    r = can_arrange([-2, 0, 2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/invalida] Entrada com valores repetidos, fora do domínio declarado pela docstring; as regras não definem o resultado
    r = can_arrange([1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/normal] Lista de tamanho cinco com quebra no último par e prefixo crescente
    r = can_arrange([2, 4, 6, 8, 7])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c22_r1():
    # [R1/normal] Quebra no índice 2 seguida de elementos crescentes maiores que o anterior
    r = can_arrange([1, 2, 0, 3, 4])
    assert type(r).__name__ == 'int'
    assert r == 2
