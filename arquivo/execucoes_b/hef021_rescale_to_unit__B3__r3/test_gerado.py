"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente uniforme, resultado esperado [0.0, 0.25, 0.5, 0.75, 1.0]
    r = rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.25, 0.5, 0.75, 1.0], rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Lista com exatamente dois elementos (menor caso válido): mínimo vira 0 e máximo vira 1
    r = rescale_to_unit([3.0, 7.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente: o menor deve virar 0 e o maior 1 independentemente da posição
    r = rescale_to_unit([5.0, 4.0, 3.0, 2.0, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.0, 0.75, 0.5, 0.25, 0.0], rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Valores desordenados: a transformação depende de min e max, não da ordem original
    r = rescale_to_unit([2.0, 9.0, 4.0, 6.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0, 0.2857142857142857, 0.5714285714285714], rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Números negativos misturados com positivos
    r = rescale_to_unit([-4.0, -2.0, 0.0, 2.0, 4.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.25, 0.5, 0.75, 1.0], rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Todos os valores negativos
    r = rescale_to_unit([-10.0, -5.0, -1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5555555555555556, 1.0], rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Números decimais pequenos com resultado conferível
    r = rescale_to_unit([0.5, 1.0, 1.5])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Maior valor aparece no meio da lista
    r = rescale_to_unit([1.0, 10.0, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0, 0.2222222222222222], rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/normal] Inteiros como float: transformação linear aplicada normalmente
    r = rescale_to_unit([0.0, 1.0, 2.0, 3.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.3333333333333333, 0.6666666666666666, 1.0], rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/fronteira] Dois elementos iguais no mínimo: min e max coincidem com o valor do mínimo, resultado mínimo
    r = rescale_to_unit([2.0, 2.0, 8.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c11_r1():
    # [R1/fronteira] Dois elementos iguais no máximo
    r = rescale_to_unit([1.0, 6.0, 6.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0, 1.0], rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Lista com dois elementos muito próximos (diferença pequena) para verificar precisão da escala
    r = rescale_to_unit([1.0, 1.001])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 1.0], rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/fronteira] Valores em escala grande: verifica a linearidade sem overflow
    r = rescale_to_unit([1000.0, 2000.0, 3000.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/fronteira] Zero como mínimo com valores positivos
    r = rescale_to_unit([0.0, 5.0, 10.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c15_r1():
    # [R1/fronteira] Zero como máximo com valores negativos
    r = rescale_to_unit([-3.0, -1.0, 0.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.6666666666666666, 1.0], rel=1e-06, abs=1e-06)


def test_c16_r1():
    # [R1/fronteira] Lista de tamanho 3 com mínimo no início e máximo no fim
    r = rescale_to_unit([0.0, 0.5, 1.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.5, 1.0], rel=1e-06, abs=1e-06)


def test_c21_r1():
    # [R1/normal] Lista de tamanho maior com valores variados para verificar a fórmula geral
    r = rescale_to_unit([3.0, 1.0, 4.0, 1.0, 5.0, 9.0, 2.0])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.25, 0.0, 0.375, 0.0, 0.5, 1.0, 0.125], rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] Valores fracionários com mínimo e máximo não inteiros
    r = rescale_to_unit([0.25, 0.75, 1.25, 2.25])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([0.0, 0.25, 0.5, 1.0], rel=1e-06, abs=1e-06)
