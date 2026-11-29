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
    # [R1/normal] Parte decimal de 10.1 é 0.1 (representação de ponto flutuante)
    assert truncate_number(10.1) == pytest.approx(0.1)


def test_c5_r1():
    # [R1/normal] Parte decimal de 100.875 é 0.875
    assert truncate_number(100.875) == pytest.approx(0.875)


def test_c6_r1():
    # [R1/normal] Parte decimal de 2.5 é 0.5
    assert truncate_number(2.5) == pytest.approx(0.5)


def test_c7_r1():
    # [R1/normal] Parte decimal de 4.125 é 0.125
    assert truncate_number(4.125) == pytest.approx(0.125)


def test_c8_r1():
    # [R1/normal] Parte decimal de 9.9 é 0.9
    assert truncate_number(9.9) == pytest.approx(0.9)


def test_c9_r1():
    # [R1/normal] Parte decimal de 12.3 é 0.3
    assert truncate_number(12.3) == pytest.approx(0.3)


def test_c10_r1():
    # [R1/normal] Parte decimal de 1000.001 é 0.001
    assert truncate_number(1000.001) == pytest.approx(0.001)


def test_c11_r1():
    # [R1/fronteira] Inteiro exato 5.0: parte decimal é 0.0
    assert truncate_number(5.0) == pytest.approx(0.0)


def test_c12_r1():
    # [R1/fronteira] Zero: parte decimal é 0.0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_c13_r1():
    # [R1/fronteira] Número muito pequeno maior que zero: parte decimal é o próprio valor
    assert truncate_number(0.001) == pytest.approx(0.001)


def test_c14_r1():
    # [R1/fronteira] Valor logo abaixo de 1: parte decimal é o próprio valor (menor que 1)
    assert truncate_number(0.999) == pytest.approx(0.999)


def test_c15_r1():
    # [R1/fronteira] Valor logo acima de um inteiro: parte decimal pequena
    assert truncate_number(3.0001) == pytest.approx(0.0001)


def test_c16_r1():
    # [R1/fronteira] Inteiro grande exato: parte decimal é 0.0
    assert truncate_number(1000000.0) == pytest.approx(0.0)


def test_c17_r1():
    # [R1/fronteira] Parte decimal de 1.0 é 0.0 (limite entre parte inteira 1 e 0)
    assert truncate_number(1.0) == pytest.approx(0.0)


def test_c18_r1():
    # [R1/fronteira] Parte decimal sempre menor que 1: 1.9999 resulta em 0.9999
    assert truncate_number(1.9999) == pytest.approx(0.9999)


def test_c19_r1():
    # [R1/normal] Número grande com parte decimal: 123456.5 resulta em 0.5
    assert truncate_number(123456.5) == pytest.approx(0.5)


def test_c20_r1():
    # [R1/normal] Parte decimal de 0.5 é 0.5 (parte inteira zero)
    assert truncate_number(0.5) == pytest.approx(0.5)


def test_c21_r1():
    # [R1/normal] Parte decimal de 8.6 é 0.6
    assert truncate_number(8.6) == pytest.approx(0.6)


def test_c22_r1():
    # [R1/normal] Parte decimal de 15.05 é 0.05
    assert truncate_number(15.05) == pytest.approx(0.05)
