"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef047_median."""

import math

import pytest

from alvo import median


def test_c1_r1():
    # [R1/normal] Lista ímpar de inteiros positivos desordenada; mediana é o elemento central após ordenar
    r = median([3, 1, 2, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Lista par com negativos e valor grande; mediana é média dos dois centrais
    r = median([-10, 4, 6, 1000, 10, 20])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(8.0, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista de tamanho par com dois elementos
    r = median([1, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Lista de tamanho ímpar com três elementos desordenados
    r = median([5, 1, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] Lista com elementos repetidos de tamanho ímpar
    r = median([2, 2, 2, 7, 7])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] Lista par com elementos repetidos
    r = median([4, 4, 4, 4])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Lista somente com números negativos de tamanho ímpar
    r = median([-5, -1, -3])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c8_r1():
    # [R1/normal] Lista de números decimais de tamanho ímpar
    r = median([1.5, 0.5, 2.5])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Lista de tamanho par com decimais, média de dois centrais não inteira
    r = median([1.0, 2.0, 3.0, 4.0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.5, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Lista já ordenada de tamanho ímpar
    r = median([1, 2, 3, 4, 5, 6, 7])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] Lista em ordem decrescente de tamanho par
    r = median([9, 7, 5, 3, 1, 0])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/normal] Lista mista com zero e negativos de tamanho ímpar
    r = median([0, -2, 2, -4, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento (menor tamanho válido)
    r = median([42])
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    r = median([-7])
    assert type(r).__name__ == 'int'
    assert r == -7


def test_c15_r1():
    # [R1/fronteira] Lista com um único elemento zero
    r = median([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/fronteira] Duas listas de tamanho 2 vs 3: limite entre par e ímpar com valores próximos
    r = median([10, 20, 30])
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c18_r1():
    # [R1/fronteira] Lista par de tamanho 4 com mediana exata entre centrais
    r = median([1, 3, 5, 7])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.0, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/fronteira] Lista com todos os elementos iguais de tamanho ímpar
    r = median([6, 6, 6])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c20_r1():
    # [R1/fronteira] Lista com valores muito próximos de tamanho par
    r = median([1, 1, 2, 2])
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/invalida] Argumento que não é lista (tipo inválido); regra não define comportamento, apenas assinatura
    r = median((1, 2, 3))
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c22_r1():
    # [R1/invalida] Lista contendo strings não numéricas, tipo inválido para mediana
    r = median(['a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'b'
