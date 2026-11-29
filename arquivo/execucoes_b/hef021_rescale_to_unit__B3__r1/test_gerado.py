"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente com passo uniforme
    r = rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.25, 0.5, 0.75, 1.0], rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Dois elementos: o menor vira 0 e o maior vira 1
    r = rescale_to_unit([2.0, 4.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente: o transform é linear e independe da ordem
    r = rescale_to_unit([5.0, 4.0, 3.0, 2.0, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.0, 0.75, 0.5, 0.25, 0.0], rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Menor elemento no meio da lista
    r = rescale_to_unit([3.0, 1.0, 2.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.0, 0.0, 0.5], rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Valores negativos e positivos misturados
    r = rescale_to_unit([-2.0, 0.0, 2.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Todos os elementos negativos
    r = rescale_to_unit([-4.0, -2.0, -1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.6666666666666666, 1.0], rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Números fracionários pequenos
    r = rescale_to_unit([0.5, 1.5, 2.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Inteiros em vez de floats
    r = rescale_to_unit([10, 20, 30])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Elementos repetidos com mínimo e máximo presentes
    r = rescale_to_unit([1.0, 3.0, 1.0, 3.0, 2.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0, 0.0, 1.0, 0.5], rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Escala de grandeza grande (valores em milhares)
    r = rescale_to_unit([1000.0, 2000.0, 4000.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.3333333333333333, 1.0], rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Limite inferior de tamanho: lista com apenas dois elementos distintos
    r = rescale_to_unit([0.0, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Lista com três elementos, primeiro é o mínimo e último o máximo
    r = rescale_to_unit([0.0, 0.5, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Lista com um elemento acima do limite de dois: deve manter a propriedade min->0, max->1
    r = rescale_to_unit([-1.0, 0.0, 1.0, 2.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.3333333333333333, 0.6666666666666666, 1.0], rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Valores muito próximos entre si (diferença pequena mas não nula)
    r = rescale_to_unit([1.0, 1.001])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/normal] Lista com passo não uniforme, verifica a proporcionalidade linear
    r = rescale_to_unit([0.0, 1.0, 4.0, 9.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.1111111111111111, 0.4444444444444444, 1.0], rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Lista com o máximo repetido no final
    r = rescale_to_unit([2.0, 4.0, 6.0, 6.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0, 1.0], rel=1e-06, abs=1e-06)
