"""Testes gerados pela condição B (agente) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/fronteira] Lista vazia deve resultar em string vazia (exemplo da docstring)
    assert concatenate([]) == ''


def test_c2_r1():
    # [R1/normal] Concatenação de três strings de um caractere cada (exemplo da docstring)
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento deve retornar esse elemento
    assert concatenate(['xyz']) == 'xyz'


def test_c4_r1():
    # [R1/normal] A ordem dos elementos deve ser preservada na concatenação
    assert concatenate(['ab', 'cd', 'ef']) == 'abcdef'


def test_c5_r1():
    # [R1/fronteira] Strings vazias dentro da lista não alteram o resultado
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_c6_r1():
    # [R1/fronteira] Lista composta apenas por strings vazias deve resultar em string vazia
    assert concatenate(['', '', '']) == ''


def test_c7_r1():
    # [R1/normal] Espaços e caracteres especiais são preservados na concatenação
    assert concatenate(['a b', ' ', 'c!']) == 'a b c!'
