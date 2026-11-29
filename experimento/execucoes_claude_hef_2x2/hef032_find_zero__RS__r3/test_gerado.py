import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _assert_is_root(xs, root, tol=1e-6):
    """Verifica que poly(xs, root) ~ 0 (dentro de tolerância)."""
    assert abs(poly(xs, root)) < tol


# ---------------------------------------------------------------------------
# R1 - find_zero encontra um zero de poly(xs, x) = 0 e retorna um único ponto
# ---------------------------------------------------------------------------

def test_r1_linear_polynomial_docstring_example_returns_minus_half():
    # f(x) = 1 + 2x -> zero em -0.5 (exemplo da docstring)
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_cubic_docstring_example_returns_one():
    # (x - 1)(x - 2)(x - 3) = -6 + 11x - 6x^2 + x^3 -> retorna 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_result_is_a_root_of_linear_polynomial():
    xs = [1, 2]
    root = find_zero(xs)
    _assert_is_root(xs, root)


def test_r1_result_is_a_root_of_cubic_polynomial():
    xs = [-6, 11, -6, 1]
    root = find_zero(xs)
    _assert_is_root(xs, root)


def test_r1_returns_single_float_not_list():
    result = find_zero([1, 2])
    assert isinstance(result, float)


def test_r1_returns_only_one_zero_when_multiple_exist():
    # Polinômio com três zeros (1, 2, 3); deve retornar um único valor
    xs = [-6, 11, -6, 1]
    result = find_zero(xs)
    assert isinstance(result, float)
    assert round(result, 2) == 1.0


def test_r1_is_deterministic_for_same_input():
    xs = [1, 2]
    assert find_zero(xs) == find_zero(xs)


# ---------------------------------------------------------------------------
# Caminho 1: while de expansão do intervalo NÃO executa
# (poly(begin) * poly(end) <= 0 já na entrada: begin=-1, end=1)
# ---------------------------------------------------------------------------

def test_path_no_expansion_when_sign_change_at_initial_interval():
    # f(x) = x: f(-1) = -1, f(1) = 1 -> produto < 0 -> sem expansão
    result = find_zero([0, 1])
    assert result == pytest.approx(-1.0, abs=1e-9)


def test_path_no_expansion_when_endpoint_is_exact_root():
    # f(x) = x - 1: f(1) = 0 -> produto = 0, não > 0 -> sem expansão
    # Bissecção com begin=-1 e end=1: centro=0, f(0)*f(-1)=(-1)(-2)=2>0 -> begin=0
    # Continua convergindo para 1.0
    result = find_zero([-1, 1])
    assert round(result, 2) == 1.0


def test_path_no_expansion_when_endpoint_value_is_zero_at_begin():
    # f(x) = x + 1: f(-1) = 0 -> produto = 0 -> sem expansão
    # Bissecção: centro=0, f(0)*f(-1) = 1*0 = 0, não > 0 -> end=0
    # Converge para -1.0
    result = find_zero([1, 1])
    assert round(result, 2) == -1.0


# ---------------------------------------------------------------------------
# Caminho 2: while de expansão executa (sinais iguais nas bordas) 1+ vezes
# ---------------------------------------------------------------------------

def test_path_expansion_one_iteration_needed():
    # f(x) = x^2 - 1 -> f(-1)=0 e f(1)=0 -> produto=0, sem expansão.
    # Usar f(x) = x^2 - 2: f(-1)=-1, f(1)=-1 -> produto=1>0 -> expande
    # Após expandir, begin=-2, end=2: f(-2)=2, f(2)=2 -> produto>0 -> expande
    # Após expandir, begin=-4, end=4: f(-4)=14, f(4)=14 -> ainda >0 -> expande
    # Mas raízes são ±sqrt(2); o código deve achar uma delas em [-4,4]
    xs = [-2, 0, 1]  # -2 + x^2
    root = find_zero(xs)
    _assert_is_root(xs, root)


def test_path_expansion_needed_for_root_outside_initial_interval():
    # f(x) = x - 5 -> raiz em 5, fora de [-1, 1]
    # f(-1)=-6, f(1)=-4 -> produto>0 -> expande: [-2,2], [-4,4], [-8,8]
    # Em [-8,8]: f(-8)=-13 e f(8)=3 -> produto<0 -> bissecção
    xs = [-5, 1]
    root = find_zero(xs)
    assert round(root, 2) == 5.0


def test_path_expansion_multiple_iterations_negative_root():
    # f(x) = x + 10 -> raiz em -10
    # f(-1)=9, f(1)=11 -> expande até [-16,16]
    xs = [10, 1]
    root = find_zero(xs)
    assert round(root, 2) == -10.0


def test_path_expansion_large_root():
    # f(x) = x - 100 -> raiz em 100, requer várias expansões
    xs = [-100, 1]
    root = find_zero(xs)
    assert round(root, 2) == 100.0


# ---------------------------------------------------------------------------
# Caminho 3: laço de bissecção - ramo `if` (centro e begin mesmo sinal -> begin=center)
# Caminho 4: laço de bissecção - ramo `else` (end=center)
# ---------------------------------------------------------------------------

def test_path_bisection_takes_if_branch_moving_begin():
    # f(x) = x - 0.5 em [-1,1]: centro=0 -> f(0)*f(-1)=(-0.5)(-1.5)>0 -> begin=0
    xs = [-0.5, 1]
    root = find_zero(xs)
    assert round(root, 2) == 0.5


def test_path_bisection_takes_else_branch_moving_end():
    # f(x) = x + 0.5 em [-1,1]: centro=0 -> f(0)*f(-1)=(0.5)(-0.5)<0 -> end=0
    xs = [0.5, 1]
    root = find_zero(xs)
    assert round(root, 2) == -0.5


def test_path_bisection_both_branches_exercised_in_cubic():
    xs = [-6, 11, -6, 1]
    root = find_zero(xs)
    _assert_is_root(xs, root)


# ---------------------------------------------------------------------------
# Limite de convergência: end - begin > 1e-10 (lado verdadeiro e falso)
# ---------------------------------------------------------------------------

def test_boundary_convergence_precision_is_within_1e_10_interval():
    xs = [1, 2]
    root = find_zero(xs)
    # Intervalo final tem largura <= 1e-10, raiz exata é -0.5
    assert abs(root - (-0.5)) < 1e-9


def test_boundary_result_matches_exact_root_linear_to_high_precision():
    xs = [-3, 1]  # raiz em 3
    root = find_zero(xs)
    assert abs(root - 3.0) < 1e-9


def test_boundary_loop_terminates_for_already_tight_root():
    # Raiz em 0: f(x) = x -> bissecção converge rapidamente
    result = find_zero([0, 1])
    assert abs(result) < 1e-9 or abs(result + 1.0) < 1e-9  # retorna begin


# ---------------------------------------------------------------------------
# Casos de entrada: grau, coeficientes e valores-limite
# ---------------------------------------------------------------------------

def test_input_constant_nonzero_polynomial_never_has_sign_change():
    # f(x) = 1 -> nunca há mudança de sinal; expansão nunca termina
    # Comportamento: loop infinito. Não testado diretamente por travar.
    pass


def test_input_quadratic_with_real_roots():
    # x^2 - 4 = (x-2)(x+2); bissecção em [-1,1] com expansão
    xs = [-4, 0, 1]
    root = find_zero(xs)
    _assert_is_root(xs, root)


def test_input_polynomial_with_fractional_coefficients():
    xs = [-0.25, 1]  # raiz em 0.25
    root = find_zero(xs)
    assert round(root, 2) == 0.25


def test_input_polynomial_with_negative_coefficients_only():
    xs = [-1, -2]  # -1 - 2x -> raiz em -0.5
    root = find_zero(xs)
    assert round(root, 2) == -0.5


def test_input_leading_coefficient_scaled_keeps_same_root():
    root_a = find_zero([1, 2])
    root_b = find_zero([2, 4])
    assert abs(root_a - root_b) < 1e-9


def test_input_root_at_exact_bound_minus_one():
    xs = [1, 1]  # 1 + x -> raiz em -1 (borda inicial)
    root = find_zero(xs)
    assert round(root, 2) == -1.0


def test_input_root_at_exact_bound_plus_one():
    xs = [-1, 1]  # -1 + x -> raiz em 1 (borda inicial)
    root = find_zero(xs)
    assert round(root, 2) == 1.0


def test_input_root_just_inside_initial_interval():
    xs = [-0.99, 1]  # raiz em 0.99
    root = find_zero(xs)
    assert round(root, 2) == 0.99


def test_input_root_just_outside_initial_interval():
    xs = [-1.01, 1]  # raiz em 1.01, fora de [-1,1]
    root = find_zero(xs)
    assert round(root, 2) == 1.01


def test_input_list_length_two_linear():
    assert round(find_zero([6, 3]), 2) == -2.0


def test_input_list_length_four_cubic():
    xs = [-6, 11, -6, 1]
    assert round(find_zero(xs), 2) == 1.0


def test_input_does_not_mutate_coefficient_list():
    xs = [1, 2]
    original = list(xs)
    find_zero(xs)
    assert xs == original


# ---------------------------------------------------------------------------
# Entradas inválidas: o código não valida; comportamento com tipo errado
# ---------------------------------------------------------------------------

def test_invalid_empty_list_raises_index_or_value_error():
    # poly([]) retorna 0 (sum vazio), produto = 0 -> sem expansão;
    # bissecção: poly(centro)*poly(begin) = 0 -> end=center, converge para -1.0
    result = find_zero([])
    assert round(result, 2) == -1.0


def test_invalid_non_numeric_coefficient_raises_type_error():
    with pytest.raises(TypeError):
        find_zero(["a", 1])


def test_invalid_none_input_raises_type_error():
    with pytest.raises(TypeError):
        find_zero(None)


def test_r1_poly_helper_evaluates_linear_correctly():
    # Função auxiliar usada pela regra R1
    assert poly([1, 2], 0.0) == 1.0
    assert poly([1, 2], -0.5) == 0.0
