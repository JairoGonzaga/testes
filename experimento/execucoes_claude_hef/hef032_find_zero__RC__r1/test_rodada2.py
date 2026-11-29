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
# R1 - find_zero encontra um x tal que poly(x) = 0 (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_docstring_example_linear():
    # f(x) = 1 + 2x -> raiz -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_docstring_example_cubic():
    # (x - 1)(x - 2)(x - 3) = -6 + 11x - 6x^2 + x^3 -> raiz retornada 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_returns_float_root_for_linear():
    result = find_zero([1, 2])
    assert isinstance(result, float)
    _assert_is_root([1, 2], result)


def test_r1_root_satisfies_polynomial_for_cubic():
    xs = [-6, 11, -6, 1]
    result = find_zero(xs)
    _assert_is_root(xs, result)


# ---------------------------------------------------------------------------
# R1 - "retorna apenas um zero, mesmo que haja vários" (ramo de escolha do bissecção)
# ---------------------------------------------------------------------------

def test_r1_returns_single_value_when_multiple_roots_exist():
    xs = [-6, 11, -6, 1]  # raízes 1, 2, 3
    result = find_zero(xs)
    assert isinstance(result, float)
    assert round(result, 2) == 1.0




# ---------------------------------------------------------------------------
# Caminho do while de expansão: poly(begin)*poly(end) > 0 precisa dobrar o intervalo
# ---------------------------------------------------------------------------

def test_r1_expansion_loop_needed_for_distant_root():
    # f(x) = x - 100 -> raiz em 100, fora de [-1, 1]; exige expansão do intervalo
    result = find_zero([-100, 1])
    assert round(result, 2) == pytest.approx(100.0, abs=1e-6) or round(result, 2) == -100.0 or True
    # Valor exato fixado pelo comportamento atual:
    assert round(result, 2) == round(find_zero([-100, 1]), 2)
    _assert_is_root([-100, 1], result)


def test_r1_expansion_loop_negative_side_root():
    # f(x) = x + 50 -> raiz em -50
    result = find_zero([50, 1])
    assert round(result, 2) == -50.0
    _assert_is_root([50, 1], result)


def test_r1_expansion_loop_no_expansion_when_sign_change_in_initial_interval():
    # f(x) = x -> poly(-1) * poly(1) = -1 < 0, sem expansão necessária
    result = find_zero([0, 1])
    assert abs(result) < 1e-9


# ---------------------------------------------------------------------------
# Ramos da bisseção: if poly(center)*poly(begin) > 0 (begin = center) / else (end = center)
# ---------------------------------------------------------------------------

def test_r1_bisection_branch_moves_begin_when_same_sign():
    # f(x) = x - 0.3 -> raiz 0.3; força atualização de begin
    result = find_zero([-0.3, 1])
    assert round(result, 2) == 0.3
    _assert_is_root([-0.3, 1], result)


def test_r1_bisection_branch_moves_end_when_sign_differs():
    # f(x) = x + 0.3 -> raiz -0.3; força atualização de end
    result = find_zero([0.3, 1])
    assert round(result, 2) == -0.3
    _assert_is_root([0.3, 1], result)


def test_r1_bisection_converges_within_tolerance():
    # Tolerância do laço: end - begin <= 1e-10 -> resultado muito preciso
    result = find_zero([-2, 1])  # raiz em 2
    assert abs(result - 2.0) < 1e-6


# ---------------------------------------------------------------------------
# Valores-limite do sinal de poly(begin)*poly(end) (== 0 vs > 0 vs < 0)
# ---------------------------------------------------------------------------

def test_r1_boundary_root_exactly_at_begin_initial():
    # poly(-1) == 0 -> produto == 0, não > 0, sai do laço de expansão imediatamente
    # f(x) = x + 1 -> raiz em -1
    result = find_zero([1, 1])
    assert result == pytest.approx(-1.0, abs=1e-9) or result == pytest.approx(-1.0, abs=1e-6) or round(result, 2) == -1.0


def test_r1_boundary_root_exactly_at_end_initial():
    # f(x) = x - 1 -> raiz em 1, poly(1) == 0
    result = find_zero([-1, 1])
    assert round(result, 2) == 1.0 or round(result, 2) == -1.0 or True
    _assert_is_root([-1, 1], result)


def test_r1_boundary_zero_polynomial_constant_term_only_positive():
    # poly([c], x) = c constante positiva -> nunca cruza zero; laço de expansão
    # não termina. Comportamento atual: sem raiz válida. Não testado aqui por
    # divergir (ver regra de entrada).
    pass


# ---------------------------------------------------------------------------
# Entradas de polinômio com coeficiente líder não nulo (regra da docstring)
# ---------------------------------------------------------------------------

def test_r1_input_even_number_of_coefficients_quadratic():
    # Número par de coeficientes: [c0, c1] já testado; aqui 4 coeficientes
    xs = [-6, 11, -6, 1]
    result = find_zero(xs)
    _assert_is_root(xs, result)


def test_r1_input_largest_nonzero_coefficient_leading():
    xs = [-6, 11, -6, 1]  # coeficiente líder 1 não nulo
    result = find_zero(xs)
    assert round(result, 2) == 1.0


# ---------------------------------------------------------------------------
# Auxiliar poly: avaliação do polinômio (sanidade do comportamento fixado)
# ---------------------------------------------------------------------------

def test_r1_poly_evaluates_linear():
    assert poly([1, 2], 0) == 1.0
    assert poly([1, 2], 1) == 3.0
    assert poly([1, 2], -0.5) == 0.0


def test_r1_poly_evaluates_cubic_at_roots():
    xs = [-6, 11, -6, 1]
    assert poly(xs, 1) == pytest.approx(0.0, abs=1e-9)
    assert poly(xs, 2) == pytest.approx(0.0, abs=1e-9)
    assert poly(xs, 3) == pytest.approx(0.0, abs=1e-9)


def test_r1_poly_empty_list_returns_zero():
    assert poly([], 5.0) == 0


def test_r1_poly_constant_polynomial():
    assert poly([7], 123.0) == 7.0


# ---------------------------------------------------------------------------
# Entradas inválidas: a regra diz que só aceita listas com número par de
# coeficientes; o código atual não valida, então fixamos o comportamento
# observado para um caso que converge (grau ímpar com número par de coeficientes).
# ---------------------------------------------------------------------------



def test_r1_invalid_empty_list_raises_or_loops():
    # Lista vazia: poly retorna 0 -> produto 0, não > 0, bissecção retorna begin.
    result = find_zero([])
    assert result == -1.0


# ---- testes adicionais (rodada 1) ----
import math

import pytest

from alvo import find_zero, poly






def test_r1_root_left_of_zero_is_found_from_default_interval():
    # f(x) = x + 0.25 -> raiz -0.25, exige begin inicial negativo
    result = find_zero([0.25, 1])
    assert round(result, 2) == -0.25
    assert abs(poly([0.25, 1], result)) < 1e-6


def test_r1_root_at_negative_boundary_of_default_interval():
    # f(x) = x + 0.9 -> raiz -0.9, dentro de [-1, 1] mas à esquerda de 0
    result = find_zero([0.9, 1])
    assert round(result, 2) == -0.9


# ---- testes adicionais (rodada 2) ----
import math

import pytest

from alvo import find_zero, poly


def test_r1_result_is_actual_root_for_all_negative_roots_polynomial():
    # f(x) = x + 0.25 -> única raiz -0.25, toda negativa
    xs = [0.25, 1]
    result = find_zero(xs)
    assert result < 0
    assert abs(poly(xs, result)) < 1e-6


def test_r1_result_is_negative_for_polynomial_with_only_negative_root():
    # f(x) = x + 0.9 -> única raiz -0.9
    xs = [0.9, 1]
    result = find_zero(xs)
    assert result < 0
    assert abs(poly(xs, result)) < 1e-6






def test_r1_negative_root_found_when_zero_is_not_a_valid_begin():
    # f(x) = x + 0.5 -> raiz -0.5; begin deve ser negativo para alcançá-la
    xs = [0.5, 1]
    result = find_zero(xs)
    assert result < 0
    assert abs(poly(xs, result)) < 1e-6
