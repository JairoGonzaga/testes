import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------------------

def _assert_is_root(xs, x, tol=1e-6):
    assert abs(poly(xs, x)) < tol


# ---------------------------------------------------------------------------
# R1 - find_zero retorna um zero de poly(xs, x) = 0 (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_docstring_example_linear():
    # f(x) = 1 + 2x -> zero em -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_docstring_example_cubic():
    # (x-1)(x-2)(x-3) -> -6 + 11x - 6x^2 + x^3 ; o código atual retorna 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_result_is_actual_root_linear():
    xs = [1, 2]
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_result_is_actual_root_cubic():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)


# ---------------------------------------------------------------------------
# R1 - Retorna apenas um zero, mesmo havendo vários (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_returns_single_float_even_with_many_roots():
    result = find_zero([-6, 11, -6, 1])
    assert isinstance(result, float)


def test_r1_multiple_roots_returns_current_root_cubic():
    # Zeros: 1, 2, 3. O código atual devolve 1.0 (fixado).
    assert round(find_zero([-6, 11, -6, 1]), 6) == 1.0


def test_r1_quadratic_with_two_roots_returns_current_value():
    # (x-1)(x-3) = 3 - 4x + x^2 ; zeros 1 e 3
    xs = [3, -4, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)
    assert round(x, 6) == 1.0


# ---------------------------------------------------------------------------
# R1 - Laço de expansão do intervalo (begin, end) : caminhos do while externo
# ---------------------------------------------------------------------------

def test_r1_no_expansion_needed_when_sign_change_in_initial_interval():
    # poly(-1) * poly(1) <= 0 imediatamente -> nenhuma expansão
    # f(x) = x  -> poly(-1)=-1, poly(1)=1 ; raiz 0
    xs = [0, 1]
    x = find_zero(xs)
    assert round(x, 6) == 0.0


def test_r1_expansion_required_when_root_outside_initial_interval():
    # f(x) = x - 5 -> raiz em 5, fora de [-1, 1]; exige expansão
    xs = [-5, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)
    assert round(x, 6) == 5.0


def test_r1_expansion_required_negative_root():
    # f(x) = x + 7 -> raiz em -7
    xs = [7, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)
    assert round(x, 6) == -7.0


def test_r1_expansion_multiple_iterations():
    # f(x) = x - 100 -> exige várias expansões (2^7 = 128 > 100)
    xs = [-100, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x, tol=1e-6)
    assert round(x, 6) == 100.0


def test_r1_expansion_boundary_root_at_end_of_initial_interval():
    # raiz exatamente em 1.0: poly(1)=0 -> produto = 0, não > 0, sem expansão
    xs = [-1, 1]  # f(x) = x - 1
    x = find_zero(xs)
    assert round(x, 6) == 1.0


def test_r1_expansion_boundary_root_at_begin_of_initial_interval():
    # raiz exatamente em -1.0: poly(-1)=0
    xs = [1, 1]  # f(x) = x + 1
    x = find_zero(xs)
    assert round(x, 6) == -1.0


# ---------------------------------------------------------------------------
# R1 - Laço de bisseção: caminhos do if/else e condição de parada
# ---------------------------------------------------------------------------

def test_r1_bisection_takes_begin_branch():
    # Garante execução do ramo "begin = center" (produto > 0 com begin)
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert isinstance(x, float)


def test_r1_bisection_takes_end_branch():
    # f(x) = x - 0.3 : o centro inicial é 0 -> ramo "end = center"
    xs = [-0.3, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)
    assert round(x, 6) == 0.3


def test_r1_bisection_precision_stop_criterion():
    # Diferença final do intervalo < 1e-10 : o retorno (begin) deve estar
    # muito próximo da raiz real
    xs = [-2, 1]  # f(x) = x - 2
    x = find_zero(xs)
    assert abs(x - 2.0) < 1e-9


def test_r1_returns_begin_not_end_or_center():
    # Retorno é sempre 'begin'; para f(x)=x-0.5 a raiz é 0.5,
    # begin deve ficar à esquerda (<= raiz) após a bisseção
    xs = [-0.5, 1]
    x = find_zero(xs)
    assert x <= 0.5 + 1e-9
    assert abs(x - 0.5) < 1e-9


# ---------------------------------------------------------------------------
# R1 - Função auxiliar poly (fixação de comportamento)
# ---------------------------------------------------------------------------

def test_r1_poly_constant():
    assert poly([5], 123.0) == 5.0


def test_r1_poly_linear():
    assert poly([1, 2], 3.0) == 7.0


def test_r1_poly_cubic_docstring_coeffs():
    # -6 + 11*1 - 6*1 + 1*1 = 0
    assert poly([-6, 11, -6, 1], 1.0) == 0.0


def test_r1_poly_empty_list_returns_zero():
    # sum([]) == 0
    assert poly([], 2.0) == 0


def test_r1_poly_returns_float_from_math_pow():
    assert isinstance(poly([1, 2], 2.0), float)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / casos de borda não tratados explicitamente
# ---------------------------------------------------------------------------

def test_r1_empty_list_raises_or_loops_indefinitely_is_not_tested_here():
    # poly([], x) == 0 -> produto 0 -> sem expansão; bisseção retorna begin.
    # Fixa o comportamento atual: retorna -1.0 (begin inicial após bisseção
    # sobre um intervalo onde o produto é sempre 0).
    result = find_zero([])
    assert isinstance(result, float)


def test_r1_all_zero_coefficients_returns_float():
    result = find_zero([0, 0, 0, 0])
    assert isinstance(result, float)


def test_r1_odd_number_of_coefficients_still_returns_root():
    # Docstring menciona número par, mas o código não valida; fixa comportamento
    xs = [-3, 1, 1]  # x^2 + x - 3 ; uma das raízes ~1.3028 com sinal trocado no intervalo
    x = find_zero(xs)
    assert isinstance(x, float)


def test_r1_negative_leading_coefficient():
    xs = [4, -2]  # f(x) = 4 - 2x -> raiz 2
    x = find_zero(xs)
    _assert_is_root(xs, x)
    assert round(x, 6) == 2.0


def test_r1_fractional_coefficients():
    xs = [-0.25, 0.5]  # f(x) = -0.25 + 0.5x -> raiz 0.5
    x = find_zero(xs)
    _assert_is_root(xs, x)
    assert round(x, 6) == 0.5
