import pytest
from alvo import circular_shift


# R1 — Deslocamento circular dos dígitos para a direita por `shift`,
# retornando string. Se shift > número de dígitos, retorna os dígitos invertidos.

def test_r1_shift_1_two_digits():
    # Exemplo da docstring: circular_shift(12, 1) == "21"
    assert circular_shift(12, 1) == "21"


def test_r1_shift_2_two_digits_equals_digit_count():
    # Exemplo da docstring: circular_shift(12, 2) == "12"
    # shift == número de dígitos => rotação completa, sem alteração
    assert circular_shift(12, 2) == "12"


def test_r1_shift_greater_than_digit_count_returns_reversed():
    # shift > número de dígitos => dígitos invertidos
    assert circular_shift(12, 3) == "21"


def test_r1_shift_much_greater_than_digit_count_returns_reversed():
    assert circular_shift(12, 10) == "21"


def test_r1_result_is_string_type():
    assert isinstance(circular_shift(12, 1), str)


def test_r1_shift_0_no_change():
    # Deslocamento zero não altera os dígitos (fronteira inferior de shift)
    assert circular_shift(12, 0) == "12"


def test_r1_three_digits_shift_1():
    # Rotação de 1 posição para a direita: "123" -> "312"
    assert circular_shift(123, 1) == "312"


def test_r1_three_digits_shift_2():
    # Rotação de 2 posições para a direita: "123" -> "231"
    assert circular_shift(123, 2) == "231"


def test_r1_three_digits_shift_equals_digit_count():
    # shift == 3 == número de dígitos => sem alteração
    assert circular_shift(123, 3) == "123"


def test_r1_three_digits_shift_greater_than_digit_count_returns_reversed():
    # shift > 3 => dígitos invertidos
    assert circular_shift(123, 4) == "321"


def test_r1_single_digit_any_shift_returns_same_digit():
    # Com um único dígito, qualquer rotação resulta no mesmo dígito;
    # shift > 1 => invertido, que também é o mesmo dígito
    assert circular_shift(7, 1) == "7"
    assert circular_shift(7, 2) == "7"
    assert circular_shift(7, 5) == "7"
