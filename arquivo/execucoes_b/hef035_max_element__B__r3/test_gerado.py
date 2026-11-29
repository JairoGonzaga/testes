"""Testes gerados pela condição B (agente) para hef035_max_element."""

import math

import pytest

from alvo import max_element


def test_c1_r1():
    # [R1/normal] Lista de inteiros positivos crescente: retorna o maior elemento, que é o último
    assert max_element([1, 2, 3]) == 3


def test_c2_r1():
    # [R1/normal] Lista mista com negativos, repetidos e zero: retorna o maior valor (123), não o de maior módulo nem o último
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_c3_r1():
    # [R1/normal] Maior elemento no início da lista
    assert max_element([10, 2, 7, 4]) == 10


def test_c4_r1():
    # [R1/normal] Lista com apenas negativos: retorna o menos negativo
    assert max_element([-10, -3, -7, -1, -20]) == -1


def test_c5_r1():
    # [R1/normal] Maior elemento repetido: retorna o valor máximo (sem duplicar ou alterar)
    assert max_element([4, 9, 2, 9, 1]) == 9


def test_c6_r1():
    # [R1/normal] Lista com números de ponto flutuante
    assert max_element([0.5, 2.75, -1.25, 2.5]) == pytest.approx(2.75)


def test_c7_r1():
    # [R1/fronteira] Lista com um único elemento: esse elemento é o máximo
    assert max_element([42]) == 42


def test_c8_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    assert max_element([-5]) == -5


def test_c9_r1():
    # [R1/fronteira] Lista com todos os elementos iguais: retorna esse valor
    assert max_element([7, 7, 7]) == 7


def test_c10_r1():
    # [R1/fronteira] Lista com zero como único elemento
    assert max_element([0]) == 0


def test_c11_r1():
    # [R1/fronteira] Lista de inteiros muito grandes: retorna o maior sem perda de precisão
    assert max_element([10**30, 10**20, 5]) == 10**30


def test_c12_r1():
    # [R1/invalida] Lista vazia não possui elemento máximo: a função deve sinalizar erro
    with pytest.raises(ValueError):
        max_element([])
