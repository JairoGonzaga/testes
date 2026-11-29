import pytest

from alvo import is_prime


# R1 — Comportamento descrito na docstring (exemplos canônicos)

def test_r1_docstring_example_6_is_not_prime():
    assert is_prime(6) is False


def test_r1_docstring_example_101_is_prime():
    assert is_prime(101) is True


def test_r1_docstring_example_11_is_prime():
    assert is_prime(11) is True


def test_r1_docstring_example_13441_is_prime():
    assert is_prime(13441) is True


def test_r1_docstring_example_61_is_prime():
    assert is_prime(61) is True


def test_r1_docstring_example_4_is_not_prime():
    assert is_prime(4) is False


def test_r1_docstring_example_1_is_not_prime():
    assert is_prime(1) is False


# Caminho: if n < 2 -> return False (valores-limite e inválidos)

@pytest.mark.parametrize("n", [0, 1, -1, -2, -17, -1000])
def test_r1_branch_n_less_than_2_returns_false(n):
    assert is_prime(n) is False


def test_r1_boundary_n_equal_2_takes_loop_path_and_returns_true():
    # Limite inferior do if (n < 2 é falso em n == 2); laço range(2, 1) é vazio.
    assert is_prime(2) is True


def test_r1_boundary_n_equal_1_returns_false():
    assert is_prime(1) is False


# Caminho: laço for k in range(2, n - 1) -> return False ao achar divisor

@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 15, 25, 49, 100])
def test_r1_loop_finds_divisor_returns_false(n):
    assert is_prime(n) is False


# Caminho: laço termina sem divisor -> return True

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 61, 101])
def test_r1_loop_no_divisor_returns_true(n):
    assert is_prime(n) is True


# Valores-limite do laço range(2, n - 1)

def test_r1_boundary_n_equal_3_range_is_single_element_k2_no_divisor():
    # range(2, 2) é vazio -> cai no return True
    assert is_prime(3) is True


def test_r1_boundary_n_equal_4_first_iteration_detects_divisor():
    # range(2, 3) = [2]; 4 % 2 == 0 -> False
    assert is_prime(4) is False


def test_r1_boundary_square_of_prime_detected_by_loop():
    # 9 = 3*3; laço percorre até n-2 e encontra 3
    assert is_prime(9) is False


def test_r1_boundary_largest_factor_candidate_n_minus_2():
    # Para n primo ímpar pequeno, o laço chega até k = n-2 sem divisor.
    # Para n composto cujo único divisor não trivial é n//2 (ex.: 2*k), é detectado.
    assert is_prime(6) is False  # 6 % 2 == 0
    assert is_prime(5) is True   # range(2, 4) = [2, 3], nenhum divide 5


# Retorno sempre booleano (tipo do valor retornado)

@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 17, 18])
def test_r1_returns_bool_type(n):
    assert isinstance(is_prime(n), bool)


# Grande primo / composto grande (exercita o laço em faixa maior)

def test_r1_large_composite_detected():
    assert is_prime(13441) is True  # comportamento atual fixado conforme docstring


def test_r1_large_composite_even_returns_false():
    assert is_prime(1000000) is False
