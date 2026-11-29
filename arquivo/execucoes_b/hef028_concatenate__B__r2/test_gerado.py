"""Testes gerados pela condição B (agente) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/fronteira] Lista vazia deve retornar string vazia (exemplo da docstring)
    assert concatenate([]) == ''


def test_c2_r1():
    # [R1/normal] Concatenação de três strings de um caractere (exemplo da docstring)
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento deve retornar esse próprio elemento
    assert concatenate(['xyz']) == 'xyz'


def test_c4_r1():
    # [R1/normal] Concatenação preserva a ordem dos elementos da lista
    assert concatenate(['ab', 'cd', 'ef']) == 'abcdef'


def test_c5_r1():
    # [R1/fronteira] Elementos vazios na lista não alteram o resultado da concatenação
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_c6_r1():
    # [R1/fronteira] Lista composta apenas por strings vazias deve retornar string vazia
    assert concatenate(['', '', '']) == ''


def test_c7_r1():
    # [R1/normal] Strings com espaços e caracteres especiais são concatenadas literalmente
    assert concatenate(['a b', ' ', 'c\n']) == 'a b c\n'
