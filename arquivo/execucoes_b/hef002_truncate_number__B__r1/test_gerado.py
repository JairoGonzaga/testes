"""Testes gerados pela condição B (agente) para hef002_truncate_number."""

import math

import pytest

from alvo import truncate_number


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: parte decimal de 3.5 é 0.5
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_c2_r1():
    # [R1/normal] Parte decimal de um número com fração menor que 0.5
    assert truncate_number(4.25) == pytest.approx(0.25)


def test_c3_r1():
    # [R1/normal] Parte decimal de um número com fração de um décimo
    assert truncate_number(10.1) == pytest.approx(0.1)


def test_c4_r1():
    # [R1/fronteira] Zero: não há parte inteira nem decimal; retorno é 0.0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_c5_r1():
    # [R1/fronteira] Número inteiro (sem parte decimal) retorna 0.0
    assert truncate_number(7.0) == pytest.approx(0.0)


def test_c6_r1():
    # [R1/fronteira] Número menor que 1: a parte inteira é 0 e a parte decimal é o próprio número
    assert truncate_number(0.75) == pytest.approx(0.75)


def test_c7_r1():
    # [R1/normal] Parte decimal sempre estritamente menor que 1 para número com fração
    assert truncate_number(99.99) == pytest.approx(0.99)
