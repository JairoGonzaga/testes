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
    # [R1/normal] Parte decimal de 10.75 é 0.75
    assert truncate_number(10.75) == pytest.approx(0.75)


def test_c4_r1():
    # [R1/normal] Parte decimal de 100.125 é 0.125
    assert truncate_number(100.125) == pytest.approx(0.125)


def test_c5_r1():
    # [R1/normal] Parte decimal de 2.9 é 0.9 (leftover sempre menor que 1)
    assert truncate_number(2.9) == pytest.approx(0.9)


def test_c6_r1():
    # [R1/normal] Parte decimal de 7.0 é 0.0 (sem parte fracionária)
    assert truncate_number(7.0) == pytest.approx(0.0)


def test_c7_r1():
    # [R1/normal] Parte decimal de 5 inteiro é 0
    assert truncate_number(5) == 0


def test_c8_r1():
    # [R1/normal] Parte decimal de 1000000.5 é 0.5
    assert truncate_number(1000000.5) == pytest.approx(0.5)


def test_c9_r1():
    # [R1/normal] Parte decimal de 12.345 é 0.345 (aprox.)
    assert truncate_number(12.345) == pytest.approx(0.345)


def test_c10_r1():
    # [R1/normal] Parte decimal de 0.75 é 0.75 (número menor que 1)
    assert truncate_number(0.75) == pytest.approx(0.75)


def test_c11_r1():
    # [R1/fronteira] Valor zero: parte inteira 0 e parte decimal 0.0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_c12_r1():
    # [R1/fronteira] Limite inferior da parte decimal: 0.001 deve retornar 0.001
    assert truncate_number(0.001) == pytest.approx(0.001)


def test_c13_r1():
    # [R1/fronteira] Próximo de 1 pelo lado inferior: 4.999 deve retornar 0.999
    assert truncate_number(4.999) == pytest.approx(0.999)


def test_c14_r1():
    # [R1/fronteira] Valor exatamente inteiro 1.0 retorna parte decimal 0.0 (leftover estritamente menor que 1)
    assert truncate_number(1.0) == pytest.approx(0.0)


def test_c15_r1():
    # [R1/fronteira] Logo acima de inteiro 2.000001 retorna 0.000001
    assert truncate_number(2.000001) == pytest.approx(1e-06)


def test_c16_r1():
    # [R1/fronteira] Número grande com fração: 10**15 + 0.5 retorna 0.5
    assert truncate_number(10**15 + 0.5) == pytest.approx(0.5)


def test_c17_r1():
    # [R1/fronteira] Número grande sem fração: 10**15 (inteiro) retorna 0
    assert truncate_number(10**15) == 0


def test_c18_r1():
    # [R1/fronteira] Parte decimal de 3.0000001 retorna 0.0000001
    assert truncate_number(3.0000001) == pytest.approx(1e-07)


def test_c19_r1():
    # [R1/fronteira] Parte decimal de 0.5 retorna 0.5
    assert truncate_number(0.5) == pytest.approx(0.5)


def test_c20_r1():
    # [R1/fronteira] Parte decimal de 99.99 retorna 0.99
    assert truncate_number(99.99) == pytest.approx(0.99)


def test_c21_r1():
    # [R1/normal] Parte decimal de 123456.789 retorna 0.789 (aprox.)
    assert truncate_number(123456.789) == pytest.approx(0.789)
