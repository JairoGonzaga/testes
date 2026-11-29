"""Testes gerados pela condição B (agente) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/fronteira] Ambas as listas vazias: total de caracteres igual (0 = 0), deve retornar a primeira lista (vazia)
    assert total_match([], []) == []


def test_c2_r1():
    # [R1/normal] lst1 tem total de caracteres (2+5=7) maior que lst2 (2+2=4); deve retornar lst2 (menor total), ignorando maiúsculas/minúsculas no conteúdo
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_c3_r1():
    # [R1/normal] lst1 tem total menor (7) que lst2 (2+2+5+7=16); deve retornar lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_c4_r1():
    # [R1/normal] lst1 total 7 e lst2 total 6 (2+2+2); lst2 é menor e deve ser retornada, mesmo com mais elementos
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_c5_r1():
    # [R1/normal] lst1 total 1 e lst2 total 5 (1+1+1+1+1); lst1 é menor e deve ser retornada
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_c6_r1():
    # [R1/fronteira] Totais de caracteres iguais (3 = 3) com listas de tamanhos diferentes; deve retornar a primeira lista (lst1)
    assert total_match(['abc'], ['a', 'b', 'c']) == ['abc']


def test_c7_r1():
    # [R1/fronteira] Totais iguais (2 = 2) com listas de mesmo tamanho; deve retornar a primeira lista
    assert total_match(['ab'], ['cd']) == ['ab']


def test_c8_r1():
    # [R1/fronteira] Uma lista vazia contra uma lista com conteúdo: total 0 < total > 0; deve retornar a lista vazia
    assert total_match([], ['a']) == []


def test_c9_r1():
    # [R1/fronteira] Lista vazia como lst2 contra lst1 com caracteres; lst2 tem total menor e deve ser retornada
    assert total_match(['a'], []) == []


def test_c10_r1():
    # [R1/fronteira] Strings vazias contam zero caracteres: lst1 total 0 e lst2 total 0 (empate); deve retornar a primeira lista
    assert total_match([''], ['', '']) == ['']
