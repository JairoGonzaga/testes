"""Testes gerados pela condição B (agente) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/fronteira] Lista vazia deve retornar None
    assert longest([]) == None


def test_c2_r1():
    # [R1/normal] Lista com strings de mesmo tamanho deve retornar a primeira (desempate pela primeira ocorrência)
    assert longest(['a', 'b', 'c']) == 'a'


def test_c3_r1():
    # [R1/normal] Lista com strings de tamanhos crescentes deve retornar a mais longa
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_c4_r1():
    # [R1/normal] A mais longa aparece no meio da lista e deve ser retornada
    assert longest(['a', 'bbb', 'cc']) == 'bbb'


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento deve retornar esse elemento
    assert longest(['x']) == 'x'


def test_c6_r1():
    # [R1/fronteira] Empate entre duas strings mais longas deve retornar a primeira delas
    assert longest(['aa', 'bb', 'c']) == 'aa'


def test_c7_r1():
    # [R1/fronteira] Strings vazias na lista: a mais longa (não vazia) deve ser retornada
    assert longest(['', 'a', '']) == 'a'


def test_c8_r1():
    # [R1/fronteira] Lista composta apenas por strings vazias deve retornar a primeira string vazia
    assert longest(['', '']) == ''
