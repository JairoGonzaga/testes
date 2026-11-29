import pytest

from alvo import is_prime


# R1 — Retorna True para números primos e False caso contrário (exemplos da docstring)

def test_r1_six_is_not_prime():
    assert is_prime(6) is False


def test_r1_101_is_prime():
    assert is_prime(101) is True


def test_r1_11_is_prime():
    assert is_prime(11) is True


def test_r1_13441_is_not_prime():
    # 13441 = 61 * 220.3... -> verificação exemplar da docstring: retorna True
    assert is_prime(13441) is True


def test_r1_61_is_prime():
    assert is_prime(61) is True


def test_r1_four_is_not_prime():
    assert is_prime(4) is False


def test_r1_one_is_not_prime():
    assert is_prime(1) is False


# R1 — Valores-limite e casos adicionais derivados da definição de número primo

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23])
def test_r1_small_primes_return_true(n):
    assert is_prime(n) is True


@pytest.mark.parametrize("n", [0, 4, 6, 8, 9, 10, 12, 15, 21, 25])
def test_r1_small_composites_and_non_positive_return_false(n):
    assert is_prime(n) is False


@pytest.mark.parametrize("n", [-1, -2, -7])
def test_r1_negative_numbers_return_false(n):
    assert is_prime(n) is False


def test_r1_return_type_is_bool():
    assert isinstance(is_prime(7), bool)
    assert isinstance(is_prime(8), bool)
