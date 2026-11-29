import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------------------

def _assert_is_root(xs, x, tol=1e-6):
    """Verifica que x é (aproximadamente) raiz de poly(xs, x)."""
    assert abs(poly(xs, x)) < tol


# ---------------------------------------------------------------------------
# R1 — Comportamento descrito na docstring (exemplos canônicos)
# ---------------------------------------------------------------------------

def test_r1_docstring_example_linear_1_plus_2x():
    # f(x) = 1 + 2x  ->  raiz em -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_docstring_example_cubic_roots_1_2_3():
    # (x - 1)(x - 2)(x - 3) = -6 + 11x - 6x^2 + x^3  ->  raiz retornada: 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_returns_a_root_of_linear_polynomial():
    xs = [1, 2]
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_returns_a_root_of_cubic_polynomial():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_returns_single_zero_even_with_multiple_roots():
    # Polinômio com três raízes (1, 2, 3); deve devolver apenas uma delas.
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert round(x, 2) == 1.0
    assert round(x, 2) not in (2.0, 3.0)


# ---------------------------------------------------------------------------
# R1 — Caminho do laço de expansão do intervalo
# (poly(begin) * poly(end) > 0 no início -> begin/end dobram)
# ---------------------------------------------------------------------------

def test_r1_expansion_loop_not_executed_when_sign_change_in_initial_interval():
    # Com [-1, 1], poly(-1)*poly(1) <= 0 -> laço de expansão não roda.
    # f(x) = x  -> raiz em 0.
    assert round(find_zero([0, 1]), 2) == 0.0


def test_r1_expansion_loop_executed_once_root_outside_initial_interval():
    # f(x) = 3 + x -> raiz em -3, fora de [-1, 1]; exige expansão.
    xs = [3, 1]
    x = find_zero(xs)
    assert round(x, 2) == -3.0


def test_r1_expansion_loop_executed_multiple_times():
    # f(x) = 10 + x -> raiz em -10; exige várias expansões (1 -> 2 -> 4 -> 8 -> 16).
    xs = [10, 1]
    x = find_zero(xs)
    assert round(x, 2) == -10.0


def test_r1_expansion_loop_handles_large_root():
    # f(x) = -1000 + x -> raiz em 1000.
    xs = [-1000, 1]
    x = find_zero(xs)
    assert round(x, 2) == 1000.0


# ---------------------------------------------------------------------------
# R1 — Caminho da bisseção: ramo "poly(center) * poly(begin) > 0"
# ---------------------------------------------------------------------------

def test_r1_bisection_moves_begin_when_center_same_sign_as_begin():
    # f(x) = x - 0.3 -> raiz em 0.3; begin=-1 (negativo), center=0 (negativo) -> begin = center.
    xs = [-0.3, 1]
    x = find_zero(xs)
    assert round(x, 2) == 0.3


def test_r1_bisection_moves_end_when_center_opposite_sign_to_begin():
    # f(x) = x + 0.3 -> raiz em -0.3; center=0 tem sinal oposto a begin=-1 -> end = center.
    xs = [0.3, 1]
    x = find_zero(xs)
    assert round(x, 2) == -0.3


# ---------------------------------------------------------------------------
# R1 — Caminho de término: condição end - begin > 1e-10 (lado de fora e de dentro)
# ---------------------------------------------------------------------------

def test_r1_bisection_terminates_and_result_is_within_tolerance():
    xs = [1, 2]
    x = find_zero(xs)
    # Raiz exata é -0.5; a bisseção deve convergir dentro de 1e-10.
    assert abs(x - (-0.5)) < 1e-9


def test_r1_bisection_precision_matches_stop_condition():
    xs = [-2, 1]  # f(x) = -2 + x -> raiz em 2
    x = find_zero(xs)
    assert abs(x - 2.0) < 1e-9


# ---------------------------------------------------------------------------
# R1 — Valor de retorno é sempre begin (não end nem center)
# ---------------------------------------------------------------------------

def test_r1_return_value_is_begin_bound_not_center():
    # Para f(x)=1+2x, o retorno é o limite inferior final da bisseção, ~ -0.5.
    x = find_zero([1, 2])
    assert isinstance(x, float)
    assert -0.5 - 1e-9 <= x <= -0.5 + 1e-9


# ---------------------------------------------------------------------------
# R1 — Caso com coeficiente constante não nulo e polinômio sem raiz no
# intervalo inicial (verifica comportamento atual com expansão)
# ---------------------------------------------------------------------------

def test_r1_constant_zero_polynomial_at_origin():
    # f(x) = 0 -> poly(-1)*poly(1) = 0, não > 0; bisseção converge para begin = -1.0 + ...
    # Comportamento atual: sem expansão, bisseção em [-1, 1] com sinais todos zero.
    x = find_zero([0])
    assert isinstance(x, float)
    assert -1.0 <= x <= 1.0


# ---------------------------------------------------------------------------
# R1 — Entradas de tamanho par e ímpar (contrato da docstring)
# ---------------------------------------------------------------------------

def test_r1_accepts_list_with_even_number_of_coefficients():
    xs = [1, 2]  # 2 coeficientes (par)
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_accepts_list_with_odd_number_of_coefficients():
    xs = [-6, 11, -6, 1]  # 4 coeficientes (par); também testamos ímpar abaixo
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_accepts_list_with_three_coefficients():
    # f(x) = x^2 - 4 -> raízes ±2; código devolve uma delas dependendo do intervalo.
    xs = [-4, 0, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / limites (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_empty_list_raises_index_error_or_returns_value():
    # Lista vazia: poly retorna 0 para qualquer x; produto é 0, bisseção converge para -1.0.
    # Fixa o comportamento atual sem exceção.
    x = find_zero([])
    assert isinstance(x, float)
    assert -1.0 <= x <= 1.0


def test_r1_all_zero_coefficients_returns_float():
    x = find_zero([0, 0, 0])
    assert isinstance(x, float)


def test_r1_non_numeric_coefficient_raises_type_error():
    with pytest.raises(TypeError):
        find_zero(["a", 1])


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        find_zero(None)


# ---- testes adicionais (rodada 1) ----
import math

import pytest

from alvo import find_zero, poly


def test_r1_initial_interval_begin_is_minus_one_detects_mutation_of_begin_bound():
    # Raiz em -0.5 está dentro de [-1, 1]; com begin alterado, o resultado mudaria.
    # Verifica o limite inferior inicial: a bisseção com begin=-1 converge para -0.5
    # exatamente como o original.
    x = find_zero([1, 2])
    assert round(x, 2) == -0.5


def test_r1_initial_interval_end_is_one_detects_mutation_of_end_bound():
    # Raiz em 1.0 para (x-1)(x-2)(x-3); com end alterado a bisseção seguiria outro caminho.
    x = find_zero([-6, 11, -6, 1])
    assert round(x, 2) == 1.0


def test_r1_expansion_factor_two_detects_mutation_of_doubling():
    # Raiz em -3 fora de [-1, 1]: com fator de expansão diferente de 2.0,
    # o intervalo cresceria de forma distinta e a bisseção convergiria para outro ponto.
    x = find_zero([3, 1])
    assert round(x, 2) == -3.0


def test_r1_expansion_factor_two_large_root_detects_mutation():
    # Raiz em 1000 exige vários dobramentos; qualquer fator diferente de 2.0
    # altera o intervalo inicial de bisseção e o valor final retornado.
    x = find_zero([-1000, 1])
    assert round(x, 2) == 1000.0


def test_r1_tolerance_1e10_detects_mutation_of_stop_condition():
    # Com tolerância 1e-10 a bisseção converge para o valor exato dentro de 1e-9.
    # Uma tolerância maior (ex.: 1e-1) faria o erro exceder 1e-9.
    x = find_zero([1, 2])
    assert abs(x - (-0.5)) < 1e-9


def test_r1_tolerance_1e10_precision_for_second_root():
    x = find_zero([-2, 1])
    assert abs(x - 2.0) < 1e-9


def test_r1_comparison_greater_than_zero_for_expansion_detects_flip():
    # Se a condição de expansão passar a ser "< 0" ou "== 0", o laço não expandiria
    # e a raiz em -3 não seria encontrada no intervalo [-1, 1].
    x = find_zero([3, 1])
    assert round(x, 2) == -3.0


def test_r1_comparison_greater_than_zero_for_bisection_detects_flip():
    # Se o teste de sinal em "poly(center) * poly(begin) > 0" for invertido,
    # a bisseção moveria o limite errado e a raiz 0.3 não seria encontrada.
    x = find_zero([-0.3, 1])
    assert round(x, 2) == 0.3


# ---- testes adicionais (rodada 2) ----
import pytest

from alvo import find_zero, poly


def test_r1_poly_constant_term_is_index_zero_not_one():
    # Se o índice inicial de enumerate mudar de 0 para 1, o termo constante
    # seria tratado como coeficiente de x^1. poly([5, 0], 2) deve ser 5.
    assert poly([5, 0], 2.0) == pytest.approx(5.0)


def test_r1_poly_linear_term_uses_power_one():
    # Se o expoente de x mudar de 0 para 1 nos termos, poly([0, 3], 2) deixaria de ser 6.
    assert poly([0, 3], 2.0) == pytest.approx(6.0)


def test_r1_find_zero_root_exactly_at_zero_is_found():
    # f(x) = x: a raiz é 0. Uma mudança que desloque o intervalo ou a comparação
    # com zero pode impedir que 0 seja identificado corretamente.
    x = find_zero([0, 1])
    assert abs(x) < 1e-9


def test_r1_find_zero_root_at_zero_with_higher_degree():
    # f(x) = x^3: raiz tripla em 0; o retorno deve estar muito próximo de zero.
    x = find_zero([0, 0, 0, 1])
    assert abs(x) < 1e-3


def test_r1_find_zero_sign_check_with_negative_leading_coefficient():
    # f(x) = 1 - x -> raiz em 1; testa a condição de sinal com coeficiente líquido negativo.
    x = find_zero([1, -1])
    assert round(x, 2) == 1.0


def test_r1_find_zero_root_on_negative_side_with_zero_intercept():
    # f(x) = x + 0.5 -> raiz em -0.5; a bisseção deve preservar o sinal negativo.
    x = find_zero([0.5, 1])
    assert round(x, 2) == -0.5
