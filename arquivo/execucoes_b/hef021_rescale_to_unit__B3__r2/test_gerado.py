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
    # [R1/normal] Lista com exatamente dois elementos (menor caso válido)
    r = rescale_to_unit([2.0, 6.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente: menor e maior devem ser mapeados para 0 e 1 independentemente da posição
    r = rescale_to_unit([5.0, 3.0, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.0, 0.5, 0.0], rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Valores desordenados com mínimo e máximo no meio da lista
    r = rescale_to_unit([3.0, 1.0, 4.0, 2.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.6666666666666666, 0.0, 1.0, 0.3333333333333333], rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Números negativos e positivos misturados
    r = rescale_to_unit([-2.0, 0.0, 2.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Somente números negativos
    r = rescale_to_unit([-10.0, -5.0, -1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5555555555555556, 1.0], rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Valores inteiros passados como float com resultado fracionário
    r = rescale_to_unit([0.0, 1.0, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.3333333333333333, 1.0], rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Valores decimais pequenos
    r = rescale_to_unit([0.1, 0.2, 0.3])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5000000000000001, 1.0], rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Valores grandes para verificar a transformação linear
    r = rescale_to_unit([1000.0, 2000.0, 4000.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.3333333333333333, 1.0], rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/normal] Mínimo e máximo repetidos ao longo da lista
    r = rescale_to_unit([1.0, 5.0, 1.0, 5.0, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0, 0.0, 1.0, 0.5], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/normal] Lista com número de elementos ímpar e valores não uniformes
    r = rescale_to_unit([0.0, 10.0, 15.0, 35.0, 20.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.2857142857142857, 0.42857142857142855, 1.0, 0.5714285714285714], rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Mínimo zero e máximo em um, valores já normalizados
    r = rescale_to_unit([0.0, 0.5, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Diferença mínima entre elementos muito pequena
    r = rescale_to_unit([1.0, 1.000001])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Lista de dois elementos com mínimo negativo e máximo positivo
    r = rescale_to_unit([-1.0, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c17_r1():
    # [R1/normal] Inteiros Python (não float) como entrada
    r = rescale_to_unit([2, 4, 6, 8])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.3333333333333333, 0.6666666666666666, 1.0], rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/normal] Lista longa com passo uniforme para verificar consistência
    r = rescale_to_unit([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.1111111111111111, 0.2222222222222222, 0.3333333333333333, 0.4444444444444444, 0.5555555555555556, 0.6666666666666666, 0.7777777777777778, 0.8888888888888888, 1.0], rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/normal] Valores fracionários com mínimo e máximo não nas extremidades da lista
    r = rescale_to_unit([2.5, 0.5, 4.5, 1.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.5, 0.0, 1.0, 0.25], rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Duas listas de tamanhos diferentes com a mesma proporção relativa
    r = rescale_to_unit([10.0, 20.0, 30.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)
