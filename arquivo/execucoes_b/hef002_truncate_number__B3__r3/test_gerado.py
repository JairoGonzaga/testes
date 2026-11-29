"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef002_truncate_number."""

import math

import pytest

from alvo import truncate_number


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: parte decimal de 3.5 deve ser 0.5
    r = truncate_number(3.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Número com parte inteira 1 e decimal 0.25
    r = truncate_number(1.25)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.25, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Número inteiro positivo pequeno com parte decimal não nula
    r = truncate_number(7.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.75, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Número com decimal 0.1 para verificar precisão de representação
    r = truncate_number(2.1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.10000000000000009, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Número maior que 1 com decimal alto (0.9)
    r = truncate_number(4.9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9000000000000004, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Número com parte inteira 10 e decimal 0.5
    r = truncate_number(10.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Número fracionário puro menor que 1
    r = truncate_number(0.75)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.75, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Número com decimal exato 0.125 (potência de dois)
    r = truncate_number(5.125)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.125, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Número com várias casas decimais
    r = truncate_number(3.14159)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.14158999999999988, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Número com parte inteira 100 e decimal 0.01
    r = truncate_number(100.01)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.010000000000005116, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Zero: parte inteira e decimal são zero, resultado deve ser 0
    r = truncate_number(0.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Inteiro exato (sem parte decimal) deve resultar em 0
    r = truncate_number(5.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Valor muito próximo de um inteiro por baixo (decimal quase 1)
    r = truncate_number(2.999)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.9990000000000001, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Valor logo acima de um inteiro (decimal pequeno)
    r = truncate_number(3.001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0009999999999998899, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Decimal mínimo representável positivo perto de zero
    r = truncate_number(0.001)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.001, rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Número inteiro representado como float grande (sem decimal)
    r = truncate_number(1000.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/normal] Número fracionário com decimal 0.6 e parte inteira 12
    r = truncate_number(12.6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5999999999999996, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/normal] Decimal 0.333 para checar parte decimal não arredondada
    r = truncate_number(8.333)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.3330000000000002, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/normal] Número com decimal 0.5 e parte inteira zero-ish de magnitude pequena
    r = truncate_number(0.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.5, rel=1e-06, abs=1e-06)
