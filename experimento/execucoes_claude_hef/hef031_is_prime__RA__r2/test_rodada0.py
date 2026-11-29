import pytest

from alvo import is_prime


# R1 - Comportamento descrito na docstring (exemplos canônicos)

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


# R1 - Caminho `if n < 2: return False` (valores-limite e inválidos)

@pytest.mark.parametrize("n", [0, -1, -2, -7, -100])
def test_r1_non_positive_numbers_return_false(n):
    assert is_prime(n) is False


def test_r1_boundary_n_equals_1_returns_false():
    assert is_prime(1) is False


def test_r1_boundary_n_equals_2_returns_true():
    # Limite inferior do ramo de verificação: 2 não passa no `n < 2`
    # e o laço `range(2, 1)` é vazio, logo retorna True.
    assert is_prime(2) is True


# R1 - Laço `for k in range(2, n - 1)` e retorno False ao achar divisor

@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 15, 21, 25, 100])
def test_r1_composite_numbers_return_false(n):
    assert is_prime(n) is False


@pytest.mark.parametrize("n", [3, 5, 7, 11, 13, 17, 19, 23, 29, 97])
def test_r1_small_primes_return_true(n):
    assert is_prime(n) is True


def test_r1_boundary_n_equals_3_returns_true():
    # Com n = 3, o laço é range(2, 2): vazio, retorna True.
    assert is_prime(3) is True


def test_r1_boundary_n_equals_4_returns_false():
    # Com n = 4, o laço é range(2, 3): k = 2 divide 4, retorna False.
    assert is_prime(4) is False


def test_r1_boundary_square_of_prime_returns_false():
    # 49 = 7 * 7: divisor encontrado apenas no meio do laço.
    assert is_prime(49) is False


def test_r1_boundary_square_of_larger_prime_returns_false():
    # 121 = 11 * 11
    assert is_prime(121) is False


def test_r1_large_prime_returns_true():
    assert is_prime(7919) is True


def test_r1_large_composite_returns_false():
    # 7919 * 2 é composto e par, detectado já em k = 2.
    assert is_prime(15838) is False


def test_r1_even_number_detected_at_first_iteration():
    assert is_prime(1000000) is False


# R1 - Retorno True ao final do laço (nenhum divisor encontrado)

def test_r1_returns_true_when_loop_completes_without_divisor():
    assert is_prime(13441) is True


def test_r1_returns_bool_type_for_prime():
    assert type(is_prime(13)) is bool


def test_r1_returns_bool_type_for_non_prime():
    assert type(is_prime(14)) is bool
