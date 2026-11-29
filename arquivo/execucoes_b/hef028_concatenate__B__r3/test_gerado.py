"""Testes gerados pela condição B (agente) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/fronteira] Lista vazia deve resultar na string vazia (exemplo da docstring)
    assert concatenate([]) == ''


def test_c2_r1():
    # [R1/normal] Lista de três strings de um caractere deve ser concatenada em ordem (exemplo da docstring)
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento deve retornar esse próprio elemento
    assert concatenate(['xyz']) == 'xyz'


def test_c4_r1():
    # [R1/normal] Strings de vários caracteres devem ser unidas preservando a ordem da lista
    assert concatenate(['ab', 'cd', 'ef']) == 'abcdef'


def test_c5_r1():
    # [R1/fronteira] Strings vazias dentro da lista não alteram o resultado da concatenação
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_c6_r1():
    # [R1/fronteira] Lista composta apenas por strings vazias deve resultar na string vazia
    assert concatenate(['', '', '']) == ''


def test_c7_r1():
    # [R1/normal] A ordem dos elementos da lista deve ser respeitada (não reordenar)
    assert concatenate(['c', 'a', 'b']) == 'cab'


def test_c8_r1():
    # [R1/normal] Duplicatas na lista devem ser mantidas na concatenação
    assert concatenate(['a', 'a', 'a']) == 'aaa'
