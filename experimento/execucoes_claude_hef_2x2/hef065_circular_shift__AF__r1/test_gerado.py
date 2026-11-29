import pytest

from alvo import circular_shift


# R1 — Deslocamento circular dos dígitos para a direita por `shift`,
# retornando string. Se shift > número de dígitos, retorna os dígitos invertidos.

def test_r1_shift_1_two_digits():
    # Exemplo da docstring: circular_shift(12, 1) == "21"
    assert circular_shift(12, 1) == "21"


def test_r1_shift_2_two_digits_full_rotation():
    # Exemplo da docstring: circular_shift(12, 2) == "12"
    # Deslocar por 2 (== número de dígitos) retorna os dígitos originais.
    assert circular_shift(12, 2) == "12"


def test_r1_shift_0_returns_original_digits():
    # Deslocamento zero não altera os dígitos.
    assert circular_shift(12, 0) == "12"


def test_r1_shift_1_three_digits():
    # Deslocamento circular à direita de 1 em 123 -> 312.
    assert circular_shift(123, 1) == "312"


def test_r1_shift_2_three_digits():
    # Deslocamento circular à direita de 2 em 123 -> 231.
    assert circular_shift(123, 2) == "231"


def test_r1_shift_equal_to_digit_count_returns_original():
    # shift == número de dígitos: rotação completa, resultado igual ao original.
    assert circular_shift(123, 3) == "123"


def test_r1_shift_greater_than_digit_count_returns_reversed():
    # shift > número de dígitos: retorna os dígitos invertidos.
    assert circular_shift(123, 4) == "321"


def test_r1_shift_much_greater_than_digit_count_returns_reversed():
    # Outro caso de shift > número de dígitos: inversão dos dígitos.
    assert circular_shift(12, 5) == "21"


def test_r1_single_digit_any_shift_greater_returns_same_digit():
    # Com um único dígito, inverter não altera o resultado.
    assert circular_shift(7, 2) == "7"


def test_r1_result_is_string_type():
    # O retorno deve ser do tipo string.
    assert isinstance(circular_shift(12, 1), str)
