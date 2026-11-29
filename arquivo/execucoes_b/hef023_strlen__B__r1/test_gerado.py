"""Testes gerados pela condição B (agente) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] String vazia deve retornar comprimento 0 (exemplo da docstring)
    assert strlen('') == 0


def test_c2_r1():
    # [R1/normal] String 'abc' deve retornar comprimento 3 (exemplo da docstring)
    assert strlen('abc') == 3


def test_c3_r1():
    # [R1/fronteira] String de um único caractere deve retornar 1 (menor comprimento não vazio)
    assert strlen('a') == 1


def test_c4_r1():
    # [R1/normal] String com espaços deve contar todos os caracteres, incluindo espaços
    assert strlen('a b c') == 5


def test_c5_r1():
    # [R1/normal] String com caracteres multibyte (acentos) deve contar caracteres e não bytes
    assert strlen('ação') == 5
