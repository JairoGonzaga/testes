import math

import pytest

from alvo import find_zero, poly


# R1: find_zero encontra x tal que poly(x) = 0 e retorna apenas um ponto de zero.
def test_r1_linear_polynomial_example_from_docstring():
    # f(x) = 1 + 2x -> zero em x = -0.5
    result = find_zero([1, 2])
    assert round(result, 2) == -0.5


def test_r1_cubic_polynomial_example_from_docstring():
    # (x - 1)(x - 2)(x - 3) = -6 + 11x - 6x^2 + x^3 -> um dos zeros é 1.0
    result = find_zero([-6, 11, -6, 1])
    assert round(result, 2) == 1.0


def test_r1_result_is_a_zero_of_poly():
    # O valor retornado deve satisfazer poly(x) ≈ 0.
    xs = [1, 2]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0.0, abs=1e-6)


def test_r1_result_is_a_zero_of_cubic_poly():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0.0, abs=1e-6)


def test_r1_returns_single_number_not_a_collection():
    # "retorna apenas um ponto de zero": o retorno é um escalar, não uma lista.
    result = find_zero([-6, 11, -6, 1])
    assert not isinstance(result, (list, tuple))
    assert isinstance(result, (int, float))


# R1 (restrição de entrada): a função só aceita listas com número par de coeficientes
# e com maior coeficiente não nulo. Entradas fora dessas condições não têm garantia de solução.
def test_r1_even_number_of_coefficients_with_nonzero_leading_gives_solution():
    # Dois coeficientes (número par), maior coeficiente não nulo -> há solução garantida.
    xs = [4, -2]  # 4 - 2x = 0 -> x = 2
    x = find_zero(xs)
    assert x == pytest.approx(2.0, abs=1e-6)


def test_r1_even_count_four_coefficients_with_nonzero_leading():
    xs = [-6, 11, -6, 1]  # 4 coeficientes, maior não nulo
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0.0, abs=1e-6)


def test_r1_input_with_odd_number_of_coefficients_is_not_guaranteed():
    # Entrada fora do contrato (número ímpar de coeficientes): a especificação
    # não garante solução, portanto não há asserção de resultado válido.
    # Apenas verificamos que a função não é obrigada a produzir zero válido aqui.
    xs = [1, 0, 1]  # x^2 + 1 não tem zero real; número ímpar de coeficientes
    with pytest.raises(Exception):
        find_zero(xs)
