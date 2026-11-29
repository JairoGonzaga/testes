import pytest

from alvo import circular_shift


# R1 — Deslocamento circular dos dígitos para a direita por `shift`,
# retornando string. Se shift > número de dígitos, retorna os dígitos invertidos.

def test_r1_shift_1_two_digits_swaps_digits():
    # Exemplo da docstring: circular_shift(12, 1) == "21"
    assert circular_shift(12, 1) == "21"


def test_r1_shift_2_two_digits_returns_original():
    # Exemplo da docstring: circular_shift(12, 2) == "12"
    # shift == número de dígitos: deslocamento completo, sem alteração.
    assert circular_shift(12, 2) == "12"


def test_r1_shift_0_returns_original_digits():
    # shift = 0 (deslocamento nulo) mantém os dígitos na ordem original.
    assert circular_shift(12345, 0) == "12345"


def test_r1_shift_1_three_digits_rotates_right():
    # Deslocamento de 1 posição à direita em 123 -> "312".
    assert circular_shift(123, 1) == "312"


def test_r1_shift_2_three_digits_rotates_right():
    # Deslocamento de 2 posições à direita em 123 -> "231".
    assert circular_shift(123, 2) == "231"


def test_r1_shift_equal_to_digit_count_returns_original():
    # Fronteira: shift == número de dígitos (5) -> sem alteração.
    assert circular_shift(12345, 5) == "12345"


def test_r1_shift_greater_than_digit_count_returns_reversed():
    # Fronteira: shift > número de dígitos -> dígitos invertidos.
    assert circular_shift(12345, 6) == "54321"


def test_r1_shift_much_greater_than_digit_count_returns_reversed():
    assert circular_shift(123, 100) == "321"


def test_r1_shift_just_above_digit_count_returns_reversed_single_digit():
    # Fronteira com um único dígito: shift = 2 > 1 dígito -> invertido (mesmo dígito).
    assert circular_shift(7, 2) == "7"


def test_r1_single_digit_shift_within_range_returns_same_digit():
    # Um dígito deslocado dentro do limite permanece o mesmo.
    assert circular_shift(7, 1) == "7"


def test_r1_returns_string_type():
    # A saída é declarada como string.
    assert isinstance(circular_shift(12, 1), str)
