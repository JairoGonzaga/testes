import pytest

from alvo import is_prime


# R1 — Retorna True para números primos e False caso contrário (exemplos da docstring)

def test_r1_six_is_not_prime():
    assert is_prime(6) is False


def test_r1_101_is_prime():
    assert is_prime(101) is True


def test_r1_11_is_prime():
    assert is_prime(11) is True


def test_r1_13441_is_prime():
    assert is_prime(13441) is True


def test_r1_61_is_prime():
    assert is_prime(61) is True


def test_r1_four_is_not_prime():
    assert is_prime(4) is False


def test_r1_one_is_not_prime():
    assert is_prime(1) is False


# R1 — Valores-limite: menores inteiros e primeiros primos

def test_r1_zero_is_not_prime():
    assert is_prime(0) is False


def test_r1_two_is_prime():
    assert is_prime(2) is True


def test_r1_three_is_prime():
    assert is_prime(3) is True


def test_r1_five_is_prime():
    assert is_prime(5) is True


# R1 — Negativos não são primos (a regra define "primo" para números; negativos não são primos)

@pytest.mark.parametrize("n", [-1, -2, -7, -101])
def test_r1_negative_numbers_are_not_prime(n):
    assert is_prime(n) is False


# R1 — Compostos pequenos e quadrados perfeitos

@pytest.mark.parametrize("n", [8, 9, 10, 12, 15, 49, 100])
def test_r1_composite_numbers_are_not_prime(n):
    assert is_prime(n) is False


# R1 — Primos conhecidos de maior magnitude

@pytest.mark.parametrize("n", [7, 13, 17, 19, 23, 29, 97, 7919])
def test_r1_known_primes_are_prime(n):
    assert is_prime(n) is True
