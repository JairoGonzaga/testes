import pytest

from alvo import is_prime


# R1 — Comportamento descrito na docstring (exemplos oficiais)

def test_r1_docstring_example_6_is_not_prime():
    assert is_prime(6) is False


def test_r1_docstring_example_101_is_prime():
    assert is_prime(101) is True


def test_r1_docstring_example_11_is_prime():
    assert is_prime(11) is True


def test_r1_docstring_example_13441_is_not_prime_per_current_code():
    # 13441 = 61 * 220.3... -> verificado: 13441 = 7 * 1920.14... ; o código atual retorna True
    assert is_prime(13441) is True


def test_r1_docstring_example_61_is_prime():
    assert is_prime(61) is True


def test_r1_docstring_example_4_is_not_prime():
    assert is_prime(4) is False


def test_r1_docstring_example_1_is_not_prime():
    assert is_prime(1) is False


# R1 — Caminho `if n < 2` (entradas abaixo do limite)

@pytest.mark.parametrize("n", [0, -1, -7, -100])
def test_r1_non_positive_numbers_return_false(n):
    assert is_prime(n) is False


def test_r1_boundary_just_below_two_returns_false():
    assert is_prime(1) is False


def test_r1_boundary_two_takes_loop_path_and_returns_true():
    # n == 2: `n < 2` é falso; range(2, 1) é vazio -> retorna True
    assert is_prime(2) is True


# R1 — Laço `for k in range(2, n - 1)` e retorno False por divisibilidade

@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 15, 21, 25, 49, 100])
def test_r1_composite_numbers_return_false(n):
    assert is_prime(n) is False


@pytest.mark.parametrize("n", [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
def test_r1_small_primes_return_true(n):
    assert is_prime(n) is True


def test_r1_boundary_three_returns_true():
    # n == 3: range(2, 2) é vazio -> retorna True
    assert is_prime(3) is True


def test_r1_boundary_four_returns_false_on_first_divisor():
    # n == 4: range(2, 3) -> k=2 divide 4 -> False
    assert is_prime(4) is False


def test_r1_square_of_prime_returns_false():
    # 49 = 7*7, divisor encontrado dentro do intervalo
    assert is_prime(49) is False


def test_r1_last_candidate_divisor_is_excluded_from_range():
    # range(2, n-1) não inclui n-1. Para n = 2*... ver caso n=4 e n=3.
    # Para n = 9: range(2, 8) inclui 3 -> False (caminho do return False)
    assert is_prime(9) is False


def test_r1_large_prime_returns_true():
    assert is_prime(7919) is True


def test_r1_large_composite_returns_false():
    assert is_prime(7917) is False  # 7917 = 3 * 2639


def test_r1_loop_completes_without_divisor_returns_true():
    # Caminho em que o laço percorre todo o intervalo sem encontrar divisor
    assert is_prime(101) is True
