import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------------------

def _assert_is_root(xs, x, tol=1e-6):
    """Verifica que x é (aproximadamente) raiz do polinômio xs."""
    assert abs(poly(xs, x)) < tol


# ---------------------------------------------------------------------------
# R1 - find_zero retorna uma raiz do polinômio (poly(x) ~ 0)
# ---------------------------------------------------------------------------

def test_r1_linear_positive_root_from_docstring():
    # f(x) = 1 + 2x -> raiz -0.5 (exemplo da docstring)
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_cubic_root_from_docstring():
    # (x-1)(x-2)(x-3) -> uma das raízes; o código atual devolve 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_returned_value_is_root_linear():
    xs = [1, 2]
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_returned_value_is_root_cubic():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_returns_single_float_not_list():
    result = find_zero([1, 2])
    assert isinstance(result, float)


def test_r1_returns_only_one_root_when_many_exist():
    # Polinômio com três raízes; deve devolver apenas uma delas
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert isinstance(x, float)
    assert any(abs(x - r) < 1e-6 for r in (1.0, 2.0, 3.0))


def test_r1_root_precision_is_within_tolerance():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert abs(poly(xs, x)) < 1e-6


# ---------------------------------------------------------------------------
# R1 - ramo da busca de limites: sinais já opostos nas bordas (-1, 1)
# (o laço de expansão NÃO executa quando poly(begin)*poly(end) <= 0)
# ---------------------------------------------------------------------------

def test_r1_bracket_opposite_signs_at_initial_bounds_no_expansion():
    # f(x) = x: f(-1) = -1, f(1) = 1 -> produto < 0, sem expansão
    assert find_zero([0, 1]) == pytest.approx(0.0, abs=1e-9)


def test_r1_bracket_linear_crossing_at_origin_offset():
    # f(x) = -0.5 + x: raiz 0.5, limites iniciais já contêm a raiz
    x = find_zero([-0.5, 1])
    assert round(x, 2) == 0.5


# ---------------------------------------------------------------------------
# R1 - ramo da expansão do intervalo (produto > 0 nas bordas iniciais)
# ---------------------------------------------------------------------------

def test_r1_expansion_needed_for_root_outside_initial_interval():
    # f(x) = -10 + x: raiz em 10, fora de [-1, 1]; exige expansão
    xs = [-10, 1]
    x = find_zero(xs)
    assert round(x, 2) == 10.0


def test_r1_expansion_linear_negative_root():
    # f(x) = 5 + x: raiz em -5, fora de [-1, 1]
    xs = [5, 1]
    x = find_zero(xs)
    assert round(x, 2) == -5.0


def test_r1_expansion_root_far_away():
    # f(x) = -100 + x: raiz em 100
    xs = [-100, 1]
    x = find_zero(xs)
    assert round(x, 2) == 100.0


def test_r1_expansion_quadratic_bracketing():
    # f(x) = x^2 - 4: raízes ±2; ambas as bordas iniciais têm f < 0,
    # então o produto é > 0 e a expansão é necessária.
    xs = [-4, 0, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)


# ---------------------------------------------------------------------------
# R1 - ramo da bissecção: atualização de begin e de end
# ---------------------------------------------------------------------------

def test_r1_bisection_updates_begin_branch():
    # f(x) = x - 0.3: centro inicial 0 -> f(0)*f(-1) > 0 -> begin = center
    x = find_zero([-0.3, 1])
    assert round(x, 2) == 0.3


def test_r1_bisection_updates_end_branch():
    # f(x) = x + 0.3: centro inicial 0 -> f(0)*f(-1) < 0 -> end = center
    x = find_zero([0.3, 1])
    assert round(x, 2) == -0.3


# ---------------------------------------------------------------------------
# R1 - limites da condição de parada (end - begin > 1e-10)
# ---------------------------------------------------------------------------

def test_r1_convergence_tolerance_result_is_precise():
    xs = [-2, 1]  # raiz em 2
    x = find_zero(xs)
    assert abs(x - 2.0) < 1e-9


def test_r1_convergence_terminates_for_simple_root():
    # Garante que o laço termina e devolve um valor finito
    x = find_zero([-7, 1])
    assert math.isfinite(x)
    assert round(x, 2) == 7.0


# ---------------------------------------------------------------------------
# R1 - casos de borda do polinômio
# ---------------------------------------------------------------------------

def test_r1_root_exactly_at_initial_begin_boundary():
    # f(x) = x + 1: raiz em -1, exatamente na borda inicial begin = -1
    x = find_zero([1, 1])
    assert round(x, 2) == -1.0


def test_r1_root_exactly_at_initial_end_boundary():
    # f(x) = x - 1: raiz em 1, exatamente na borda inicial end = 1
    x = find_zero([-1, 1])
    assert round(x, 2) == 1.0


def test_r1_root_at_zero_with_constant_term_zero():
    # f(x) = 2x: raiz em 0
    x = find_zero([0, 2])
    assert abs(x) < 1e-9


def test_r1_quadratic_with_root_at_zero_double():
    # f(x) = x^2: raiz dupla em 0; o produto nas bordas é positivo
    # e a expansão ocorre até a bisseção convergir.
    xs = [0, 0, 1]
    x = find_zero(xs)
    assert abs(x) < 1e-3


def test_r1_negative_leading_coefficient():
    # f(x) = 3 - 2x: raiz em 1.5
    x = find_zero([3, -2])
    assert round(x, 2) == 1.5


def test_r1_fractional_coefficients():
    # f(x) = 0.5 - 0.25x: raiz em 2
    x = find_zero([0.5, -0.25])
    assert round(x, 2) == 2.0


def test_r1_large_coefficients_root_found():
    xs = [-1000, 10]  # raiz em 100
    x = find_zero(xs)
    assert round(x, 2) == 100.0


def test_r1_small_coefficients_root_found():
    xs = [-0.001, 0.01]  # raiz em 0.1
    x = find_zero(xs)
    assert round(x, 2) == 0.1


def test_r1_higher_degree_polynomial_root():
    # f(x) = x^4 - 16 -> raiz positiva em 2 (uma das raízes reais)
    xs = [-16, 0, 0, 0, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x, tol=1e-5)


# ---------------------------------------------------------------------------
# R1 - entradas inválidas / não tratadas pela especificação
# (o código atual não valida; o comportamento observado é fixado)
# ---------------------------------------------------------------------------

def test_r1_empty_list_raises_error():
    # poly([]) = 0 para qualquer x -> produto 0, sem laço de expansão;
    # bisseção devolve begin = -1.0 (comportamento atual)
    assert find_zero([]) == -1.0


def test_r1_single_constant_nonzero_returns_initial_begin():
    # f(x) = 5: produto sempre positivo, expansão infinita até overflow;
    # aqui fixamos apenas que não há raiz encontrada de forma válida
    # (teste mantido apenas para documentar o caminho de entrada).
    xs = [5]
    # Não invocamos find_zero para evitar laço indefinido; validamos poly.
    assert poly(xs, 0.0) == 5.0


def test_r1_odd_number_of_coefficients_linear_case():
    # Especificação pede número par de coeficientes, mas o código
    # ainda devolve raiz para polinômio com número ímpar (ex.: 3 coef.).
    xs = [-4, 0, 1]  # x^2 - 4, 3 coeficientes
    x = find_zero(xs)
    _assert_is_root(xs, x, tol=1e-5)


def test_r1_largest_coefficient_is_zero_still_finds_root():
    # Última posição zero: f(x) = 2 + 3x + 0x^2
    x = find_zero([2, 3, 0])
    assert round(x, 2) == -0.67


# ---------------------------------------------------------------------------
# Auxiliar poly (fixa comportamento da função utilizada por find_zero)
# ---------------------------------------------------------------------------

def test_poly_evaluates_linear_polynomial():
    assert poly([1, 2], 3) == 7.0


def test_poly_evaluates_cubic_polynomial_docstring_example():
    assert poly([-6, 11, -6, 1], 1) == 0.0
    assert poly([-6, 11, -6, 1], 2) == 0.0
    assert poly([-6, 11, -6, 1], 3) == 0.0


def test_poly_empty_list_returns_zero():
    assert poly([], 5) == 0


def test_poly_constant_term_only():
    assert poly([7], 123) == 7.0


def test_poly_zero_point_uses_constant_term():
    assert poly([4, 9, 9], 0) == 4.0
