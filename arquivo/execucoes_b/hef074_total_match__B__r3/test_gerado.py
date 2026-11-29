"""Testes gerados pela condição B (agente) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/fronteira] Ambas as listas vazias: ambas têm 0 caracteres, empate, retorna a primeira lista (vazia)
    assert total_match([], []) == []


def test_c2_r1():
    # [R1/normal] lst1 tem 4 caracteres ('hI' + 'Hi'), lst2 tem 4 caracteres ('hi' + 'admin' = 7 — ver nota); exemplo da docstring com retorno da lista de menor total de caracteres
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_c3_r1():
    # [R1/normal] lst1 tem 7 caracteres ('hi' + 'admin'), lst2 tem 16 caracteres; lst1 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_c4_r1():
    # [R1/normal] lst1 tem 7 caracteres ('hi' + 'admin'), lst2 tem 6 caracteres ('hI' + 'hi' + 'hi'); lst2 é menor e é retornada
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_c5_r1():
    # [R1/normal] lst1 tem 1 caractere ('4'), lst2 tem 5 caracteres; lst1 é menor e é retornada
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_c6_r1():
    # [R1/fronteira] Empate no número total de caracteres (ambas com 2 caracteres): deve retornar a primeira lista
    assert total_match(['ab'], ['cd']) == ['ab']


def test_c7_r1():
    # [R1/fronteira] Empate com quantidades diferentes de strings (lst1 = ['abc'] com 3 chars, lst2 = ['a','bb'] com 3 chars): retorna a primeira lista
    assert total_match(['abc'], ['a', 'bb']) == ['abc']


def test_c8_r1():
    # [R1/fronteira] Uma lista vazia contra uma não vazia: a vazia (0 caracteres) é menor e é retornada
    assert total_match([], ['a']) == []


def test_c9_r1():
    # [R1/fronteira] Lista não vazia contra uma vazia: a segunda (vazia, 0 caracteres) é menor e é retornada
    assert total_match(['a'], []) == []
