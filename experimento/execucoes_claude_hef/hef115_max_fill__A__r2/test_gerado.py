import math
import pytest

from alvo import max_fill


# R1 — Exemplos da docstring

def test_r1_example_1_returns_6():
    # Exemplo 1: grid [[0,0,1,0],[0,1,0,0],[1,1,1,1]], capacidade 1 -> 6 baldes
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_example_2_returns_5():
    # Exemplo 2: grid [[0,0,1,1],[0,0,0,0],[1,1,1,1],[0,1,1,1]], capacidade 2 -> 5 baldes
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_example_3_empty_wells_returns_0():
    # Exemplo 3: poços sem água -> 0 baldes
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# R1 — Cálculo: número de baldes = soma sobre cada poço de ceil(unidades / capacidade)

def test_r1_single_well_exact_multiple_of_capacity():
    # 4 unidades, capacidade 2 -> ceil(4/2) = 2
    assert max_fill([[1, 1, 1, 1]], 2) == 2


def test_r1_single_well_not_multiple_of_capacity_rounds_up():
    # 3 unidades, capacidade 2 -> ceil(3/2) = 2
    assert max_fill([[1, 1, 1, 0]], 2) == 2


def test_r1_single_well_less_than_capacity_needs_one_bucket():
    # 1 unidade, capacidade 10 -> 1 balde
    assert max_fill([[0, 1, 0]], 10) == 1


def test_r1_each_well_counted_independently():
    # Dois poços: 3 unidades (cap 2 -> 2 baldes) e 1 unidade (cap 2 -> 1 balde) = 3
    grid = [[1, 1, 1], [1]]
    assert max_fill(grid, 2) == 3


def test_r1_capacity_one_counts_each_unit():
    # Com capacidade 1, cada unidade exige um balde: total = soma de unidades
    grid = [[1, 0, 1], [1, 1, 0]]
    assert max_fill(grid, 1) == 4


def test_r1_rows_with_no_water_contribute_zero():
    # Linhas vazias não somam baldes
    grid = [[0, 0], [1, 1], [0, 0], [1, 0]]
    assert max_fill(grid, 2) == 2


# R1 — Valores-limite de capacidade (1 <= capacity <= 10)

def test_r1_boundary_capacity_minimum_1():
    grid = [[1, 1], [1, 0]]
    assert max_fill(grid, 1) == 3


def test_r1_boundary_capacity_maximum_10():
    # 10 unidades em um poço, capacidade 10 -> 1 balde
    grid = [[1] * 10]
    assert max_fill(grid, 10) == 1


def test_r1_boundary_capacity_maximum_10_with_11_units():
    # 11 unidades, capacidade 10 -> ceil(11/10) = 2
    grid = [[1] * 11]
    assert max_fill(grid, 10) == 2


# R1 — Valores-limite de dimensão da grade (1 <= grid.length <= 10^2)

def test_r1_boundary_single_row_single_column_with_water():
    assert max_fill([[1]], 1) == 1


def test_r1_boundary_single_row_single_column_empty():
    assert max_fill([[0]], 1) == 0


def test_r1_boundary_maximum_100_rows():
    # 100 poços, cada um com 1 unidade, capacidade 1 -> 100 baldes
    grid = [[1] for _ in range(100)]
    assert max_fill(grid, 1) == 100


def test_r1_boundary_maximum_100_columns():
    # Um poço com 100 colunas cheias, capacidade 10 -> ceil(100/10) = 10
    grid = [[1] * 100]
    assert max_fill(grid, 10) == 10


# R1 — Grade toda cheia

def test_r1_fully_filled_grid():
    # 3x3 cheia, capacidade 3 -> cada poço exige 1 balde = 3
    grid = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
    assert max_fill(grid, 3) == 3


def test_r1_fully_filled_grid_capacity_one():
    # 2x3 cheia, capacidade 1 -> 6 unidades = 6 baldes
    grid = [[1, 1, 1], [1, 1, 1]]
    assert max_fill(grid, 1) == 6


# R1 — Entradas inválidas: a especificação não define o comportamento para entradas
# fora das restrições, portanto não são testadas aqui.
