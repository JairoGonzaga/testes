"""Testes gerados pela condição B (agente) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/normal] Duas listas vazias: ambas têm 0 caracteres, empate, retorna a primeira (vazia)
    assert total_match([], []) == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 6 caracteres e lst2 tem 4 (hI, Hi), lst2 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 7 caracteres e lst2 tem 8, lst1 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 7 caracteres e lst2 tem 6, lst2 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 1 caractere e lst2 tem 5, lst1 é menor e é retornada
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_c6_r1():
    # [R1/fronteira] Empate de caracteres com listas de tamanhos diferentes: ambas somam 2 caracteres, deve retornar a primeira lista
    assert total_match(['ab'], ['c', 'd']) == ['ab']


def test_c7_r1():
    # [R1/fronteira] Empate com a segunda lista de tamanho diferente: lst1 tem 2 caracteres e lst2 tem 2, retorna a primeira
    assert total_match(['a', 'b'], ['cd']) == ['a', 'b']


def test_c8_r1():
    # [R1/fronteira] Lista vazia contra lista com conteúdo: lst1 tem 0 caracteres e lst2 tem 1, lst1 (vazia) é retornada
    assert total_match([], ['a']) == []


def test_c9_r1():
    # [R1/fronteira] Lista vazia contra lista com conteúdo, invertida: lst2 vazia tem 0 caracteres, é retornada
    assert total_match(['a'], []) == []


def test_c10_r1():
    # [R1/fronteira] Strings vazias contam como zero caracteres: lst1 tem 0 e lst2 tem 0, empate, retorna a primeira
    assert total_match(['', ''], ['']) == ['', '']
