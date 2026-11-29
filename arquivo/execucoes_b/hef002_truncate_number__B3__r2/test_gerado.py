"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef002_truncate_number."""

import math

import pytest

from alvo import truncate_number


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 3.5 deve retornar a parte decimal 0.5
    r = truncate_number(3.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Número com parte decimal pequena e parte inteira 1
    r = truncate_number(1.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.25, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Número com parte inteira 10 e decimal 0.75
    r = truncate_number(10.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.75, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Número com parte inteira 100 e decimal 0.125 (exato em binário)
    r = truncate_number(100.125)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.125, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Número com parte inteira 7 e decimal 0.9
    r = truncate_number(7.9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9000000000000004, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Número com parte inteira 2 e decimal 0.333
    r = truncate_number(2.333)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.3330000000000002, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Número com parte inteira 5 e decimal 0.5 (outro caso de meio)
    r = truncate_number(5.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Número com parte inteira 12 e decimal 0.01
    r = truncate_number(12.01)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.009999999999999787, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/fronteira] Zero: não há parte inteira nem decimal
    r = truncate_number(0.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/fronteira] Número estritamente menor que 1: a parte decimal é o próprio número
    r = truncate_number(0.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.75, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Número inteiro exato 4.0: a parte decimal deve ser zero
    r = truncate_number(4.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Logo abaixo de um inteiro (3.999): decimal próximo de 1 mas menor que 1
    r = truncate_number(3.999)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9990000000000001, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Logo acima de um inteiro (3.001): decimal pequeno
    r = truncate_number(3.001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0009999999999998899, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Valor 1.0 exato: fronteira inteira com parte decimal zero
    r = truncate_number(1.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Valor 0.5 em número sem parte inteira
    r = truncate_number(0.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/normal] Número com parte inteira 0 e decimal 0.2
    r = truncate_number(0.2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.2, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/normal] Número grande com decimal 0.5 (parte inteira alta)
    r = truncate_number(1000.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/normal] Número com parte inteira 9 e decimal 0.25
    r = truncate_number(9.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.25, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/normal] Número com parte inteira 6 e decimal 0.875
    r = truncate_number(6.875)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.875, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/normal] Número com parte inteira 3 e decimal 0.0625
    r = truncate_number(3.0625)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0625, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/normal] Número com parte inteira 15 e decimal 0.4
    r = truncate_number(15.4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.40000000000000036, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Número com parte inteira 20 e decimal 0.6
    r = truncate_number(20.6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.6000000000000014, rel=1e-06, abs=1e-06)
