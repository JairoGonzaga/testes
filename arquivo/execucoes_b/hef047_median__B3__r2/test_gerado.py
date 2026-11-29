"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] Lista ímpar desordenada: mediana é o elemento central após ordenar
    r = median([3, 1, 2, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Lista par com negativos e valor grande: mediana é a média dos dois centrais
    r = median([-10, 4, 6, 1000, 10, 20])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(8.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista de um único elemento: a mediana é o próprio elemento
    r = median([7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c4_r1():
    # [R1/normal] Lista de dois elementos: média dos dois
    r = median([1, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Lista ímpar já ordenada crescente
    r = median([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Lista ímpar ordenada decrescente
    r = median([5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Lista par ordenada crescente
    r = median([1, 2, 3, 4])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Lista com todos os elementos iguais
    r = median([4, 4, 4, 4])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Lista com apenas valores negativos (ímpar)
    r = median([-5, -1, -3])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c10_r1():
    # [R1/normal] Lista com números decimais (ímpar)
    r = median([0.5, 2.5, 1.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Lista com duplicatas que afetam a posição central
    r = median([1, 1, 2, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/normal] Lista par com zero e negativo nos centrais
    r = median([-2, 0, 3, 8])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Menor tamanho ímpar (1 elemento) com valor zero
    r = median([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Menor tamanho par (2 elementos) com valores iguais
    r = median([5, 5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(5.0, rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Limite ímpar/par: 3 elementos, mediana no meio após ordenar
    r = median([10, 30, 20])
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c16_r1():
    # [R1/fronteira] Limite: 4 elementos, mediana é média dos dois centrais após ordenar
    r = median([10, 40, 20, 30])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(25.0, rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/fronteira] Valor grande dominante não altera mediana em lista ímpar
    r = median([1, 2, 1000])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Lista par com valores negativos próximos de zero
    r = median([-1, 1])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.0, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/fronteira] Lista par com mediana resultando em valor não inteiro exato
    r = median([1, 2, 3, 6])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/fronteira] Lista ímpar com elementos negativos e positivos misturados
    r = median([-3, 0, 3, 6, -6])
    assert type(r).__name__ == 'int'
    assert r == 0
