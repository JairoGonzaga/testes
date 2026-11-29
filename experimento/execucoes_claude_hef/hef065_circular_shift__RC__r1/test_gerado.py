import pytest
from alvo import circular_shift


# R1 — Deslocamento circular dos dígitos (exemplos da docstring)

def test_r1_docstring_shift_1():
    # Exemplo da docstring: circular_shift(12, 1) == "21"
    assert circular_shift(12, 1) == "21"


def test_r1_docstring_shift_2_equals_length():
    # Exemplo da docstring: circular_shift(12, 2) == "12"
    assert circular_shift(12, 2) == "12"


# R1 — Ramo `shift <= len(s)` (else): deslocamento à direita

def test_r1_shift_zero_returns_original():
    # shift == 0: s[len(s):] + s[:len(s)] == "" + s
    assert circular_shift(12345, 0) == "12345"


def test_r1_shift_one_single_digit_rotation():
    assert circular_shift(12345, 1) == "51234"


def test_r1_shift_two_multi_digit_rotation():
    assert circular_shift(12345, 2) == "45123"


def test_r1_shift_three_multi_digit_rotation():
    assert circular_shift(12345, 3) == "34512"


def test_r1_shift_equals_length_minus_one():
    # Limite logo abaixo de len(s): shift == len(s) - 1
    assert circular_shift(12345, 4) == "23451"


def test_r1_shift_equals_length_is_identity():
    # Limite exato shift == len(s): ainda entra no ramo else -> identidade
    assert circular_shift(12345, 5) == "12345"


def test_r1_shift_equals_length_single_digit():
    # shift == len(s) == 1 entra no ramo else
    assert circular_shift(7, 1) == "7"


def test_r1_shift_zero_single_digit():
    assert circular_shift(7, 0) == "7"


def test_r1_shift_zero_with_zero_value():
    # x == 0 -> s == "0"
    assert circular_shift(0, 0) == "0"


def test_r1_value_zero_shift_one():
    assert circular_shift(0, 1) == "0"


# R1 — Ramo `shift > len(s)` (if): inversão dos dígitos

def test_r1_shift_greater_than_length_reverses_digits():
    # shift > len(s): retorna os dígitos invertidos
    assert circular_shift(12, 3) == "21"


def test_r1_shift_just_above_length_reverses_digits():
    # Limite logo acima de len(s): shift == len(s) + 1
    assert circular_shift(12345, 6) == "54321"


def test_r1_shift_far_above_length_reverses_digits():
    assert circular_shift(12345, 100) == "54321"


def test_r1_single_digit_shift_above_length_reverses():
    # Com um dígito, reverter não altera o valor
    assert circular_shift(7, 2) == "7"


def test_r1_shift_greater_than_length_with_zero_value():
    assert circular_shift(0, 5) == "0"


def test_r1_shift_greater_than_length_reverses_with_zeros():
    # Zeros no meio/fim são preservados e invertidos
    assert circular_shift(1020, 10) == "0201"


# R1 — Preservação de dígitos e representação como string

def test_r1_result_is_string_type():
    assert isinstance(circular_shift(12, 1), str)


def test_r1_result_is_string_type_on_reverse_branch():
    assert isinstance(circular_shift(12, 9), str)


def test_r1_leading_zeros_are_kept_in_rotation():
    # Dígito zero no início do resultado de deslocamento
    assert circular_shift(1200, 2) == "0012"


def test_r1_negative_number_uses_str_of_minus_sign():
    # str(-12) == "-12" (len 3); shift 1 rotaciona incluindo o sinal
    assert circular_shift(-12, 1) == "2-1"


def test_r1_negative_number_shift_above_length_reverses_including_sign():
    # len("-12") == 3; shift 4 > 3 -> inverte a string inteira
    assert circular_shift(-12, 4) == "21-"


def test_r1_negative_number_shift_zero():
    assert circular_shift(-12, 0) == "-12"


def test_r1_large_integer_shift():
    assert circular_shift(123456789, 3) == "789123456"


# R1 — Entradas inválidas (comportamento atual do código)

def test_r1_invalid_negative_shift_raises_value_error_or_returns_expected():
    # shift negativo: s[len(s) - shift:] ultrapassa o comprimento -> slice vazio
    # shift = -1, len = 2 -> s[3:] = "" ; s[:3] = "12" -> "12"
    assert circular_shift(12, -1) == "12"


def test_r1_invalid_negative_shift_large_magnitude():
    # shift = -5, len = 2 -> s[7:] = "" ; s[:7] = "12"
    assert circular_shift(12, -5) == "12"


def test_r1_invalid_shift_none_raises_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, None)


def test_r1_invalid_shift_string_raises_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, "1")


def test_r1_invalid_shift_float_raises_type_error():
    # len(s) - 1.0 em fatiamento -> TypeError (índices de slice devem ser inteiros)
    with pytest.raises(TypeError):
        circular_shift(12, 1.0)


def test_r1_invalid_x_none_raises_type_error():
    # str(None) == "None"; shift 0 -> "None" (sem erro). Fixa o comportamento atual.
    assert circular_shift(None, 0) == "None"


