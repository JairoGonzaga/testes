"""Testes gerados pela condição B (agente) para hef002_truncate_number."""

import math

import pytest

from alvo import truncate_number


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: a parte decimal de 3.5 é 0.5
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_c2_r1():
    # [R1/normal] Número com parte decimal menor que 1 e parte inteira zero retorna o próprio valor
    assert truncate_number(0.25) == pytest.approx(0.25)


def test_c3_r1():
    # [R1/normal] Parte decimal de 12.75 é 0.75
    assert truncate_number(12.75) == pytest.approx(0.75)


def test_c4_r1():
    # [R1/fronteira] Número inteiro positivo não possui parte decimal, retorna 0
    assert truncate_number(7.0) == pytest.approx(0.0)


def test_c5_r1():
    # [R1/fronteira] Zero não possui parte decimal, retorna 0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_c6_r1():
    # [R1/fronteira] Parte decimal sempre é menor que 1, mesmo para valor próximo de um inteiro
    assert truncate_number(4.999) == pytest.approx(0.999)


def test_c7_r1():
    # [R1/normal] Valor com muitas casas decimais preserva a parte fracionária
    assert truncate_number(1.123) == pytest.approx(0.123)
