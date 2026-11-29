"""Testes gerados pela condição B (agente) para hef002_truncate_number."""

import math

import pytest

from alvo import truncate_number


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: a parte decimal de 3.5 é 0.5
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_c2_r1():
    # [R1/normal] Número com parte decimal menor que 1 (1.25) devolve apenas a parte decimal 0.25
    assert truncate_number(1.25) == pytest.approx(0.25)


def test_c3_r1():
    # [R1/normal] Número com parte inteira maior (12.75) devolve a parte decimal 0.75
    assert truncate_number(12.75) == pytest.approx(0.75)


def test_c4_r1():
    # [R1/fronteira] Número inteiro positivo (7.0) não possui parte decimal, retorna 0.0
    assert truncate_number(7.0) == pytest.approx(0.0)


def test_c5_r1():
    # [R1/fronteira] Zero: a parte inteira e a decimal são ambas zero, retorna 0.0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_c6_r1():
    # [R1/fronteira] Número menor que 1 positivo (0.8): a parte inteira é 0 e a parte decimal é o próprio número
    assert truncate_number(0.8) == pytest.approx(0.8)


def test_c7_r1():
    # [R1/fronteira] Parte decimal sempre menor que 1: resultado para 99.999 é menor que 1
    assert truncate_number(99.999) == pytest.approx(0.999)
