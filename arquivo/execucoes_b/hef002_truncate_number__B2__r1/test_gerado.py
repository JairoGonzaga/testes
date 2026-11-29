"""Testes gerados pela condição B2 (agente v2) para hef002_truncate_number."""

import math

import pytest

from alvo import truncate_number


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: parte decimal de 3.5 é 0.5
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_c2_r1():
    # [R1/normal] Parte decimal de 1.25 é 0.25
    assert truncate_number(1.25) == pytest.approx(0.25)


def test_c3_r1():
    # [R1/normal] Parte decimal de 7.75 é 0.75
    assert truncate_number(7.75) == pytest.approx(0.75)


def test_c4_r1():
    # [R1/normal] Parte decimal de 10.1 é 0.1
    assert truncate_number(10.1) == pytest.approx(0.1)


def test_c5_r1():
    # [R1/normal] Parte decimal de 100.875 é 0.875
    assert truncate_number(100.875) == pytest.approx(0.875)


def test_c6_r1():
    # [R1/normal] Parte decimal de 2.5 é 0.5
    assert truncate_number(2.5) == pytest.approx(0.5)


def test_c7_r1():
    # [R1/normal] Parte decimal de 9.125 é 0.125
    assert truncate_number(9.125) == pytest.approx(0.125)


def test_c8_r1():
    # [R1/normal] Parte decimal de 42.0625 é 0.0625
    assert truncate_number(42.0625) == pytest.approx(0.0625)


def test_c9_r1():
    # [R1/normal] Parte decimal de 1000.001 é 0.001
    assert truncate_number(1000.001) == pytest.approx(0.001)


def test_c10_r1():
    # [R1/fronteira] Zero: parte inteira 0, parte decimal 0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_c11_r1():
    # [R1/fronteira] Número inteiro (sem parte decimal) retorna 0
    assert truncate_number(5.0) == pytest.approx(0.0)


def test_c12_r1():
    # [R1/fronteira] Número menor que 1 retorna ele mesmo, pois a parte inteira é 0
    assert truncate_number(0.75) == pytest.approx(0.75)


def test_c13_r1():
    # [R1/fronteira] Valor muito próximo de 1 por baixo: parte decimal é quase 1 mas sempre menor que 1
    assert truncate_number(0.999) == pytest.approx(0.999)


def test_c14_r1():
    # [R1/fronteira] Valor 1.0 inteiro: parte decimal 0, sempre menor que 1
    assert truncate_number(1.0) == pytest.approx(0.0)


def test_c15_r1():
    # [R1/fronteira] Valor 1.999 (logo acima do inteiro 1): parte decimal 0.999
    assert truncate_number(1.999) == pytest.approx(0.999)


def test_c16_r1():
    # [R1/fronteira] Valor 2.0001: parte decimal 0.0001
    assert truncate_number(2.0001) == pytest.approx(0.0001)


def test_c17_r1():
    # [R1/normal] Número grande com parte decimal: 123456.5 retorna 0.5
    assert truncate_number(123456.5) == pytest.approx(0.5)


def test_c18_r1():
    # [R1/normal] Parte decimal de 3.0625 é 0.0625
    assert truncate_number(3.0625) == pytest.approx(0.0625)


def test_c19_r1():
    # [R1/normal] Parte decimal de 15.3 é 0.3
    assert truncate_number(15.3) == pytest.approx(0.3)


def test_c20_r1():
    # [R1/normal] Parte decimal de 8.6 é 0.6
    assert truncate_number(8.6) == pytest.approx(0.6)
