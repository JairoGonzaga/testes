import pytest
from alvo import circular_shift


# R1: deslocamento circular dos dígitos para a direita, retorno como string.
# Exemplos da docstring.

def test_r1_docstring_example_shift_1():
    assert circular_shift(12, 1) == "21"


def test_r1_docstring_example_shift_2_equals_length():
    # shift == len(s): fatia s[0:] + s[:0] mantém a ordem original.
    assert circular_shift(12, 2) == "12"


# R1 / caminho "else": shift <= len(s), deslocamento estritamente interno.

def test_r1_three_digits_shift_1():
    # s = "123", len 3, shift 1 -> s[2:] + s[:2] = "3" + "12"
    assert circular_shift(123, 1) == "312"


def test_r1_three_digits_shift_2():
    # s = "123", shift 2 -> s[1:] + s[:1] = "23" + "1"
    assert circular_shift(123, 2) == "231"


def test_r1_four_digits_shift_1():
    assert circular_shift(1234, 1) == "4123"


def test_r1_four_digits_shift_3():
    assert circular_shift(1234, 3) == "2341"


def test_r1_five_digits_shift_2():
    assert circular_shift(12345, 2) == "45123"


# R1 / valor-limite: shift == len(s) (ramo "else", fatia vazia à direita).

def test_r1_boundary_shift_equals_length_single_digit():
    # len 1, shift 1 -> s[0:] + s[:0] = "5"
    assert circular_shift(5, 1) == "5"


def test_r1_boundary_shift_equals_length_three_digits():
    assert circular_shift(123, 3) == "123"


def test_r1_boundary_shift_equals_length_five_digits():
    assert circular_shift(12345, 5) == "12345"


# R1 / valor-limite: shift == len(s) + 1 (primeiro valor que aciona o ramo "if").

def test_r1_boundary_shift_length_plus_one_reverses():
    # len 2, shift 3 > 2 -> reverso
    assert circular_shift(12, 3) == "21"


def test_r1_boundary_shift_length_plus_one_three_digits():
    assert circular_shift(123, 4) == "321"


# R1 / ramo "if": shift > len(s) retorna os dígitos invertidos.
# Relacionado a R1 da especificação ("If shift > number of digits, return digits reversed").

def test_r1_shift_greater_than_length_reverses_digits():
    assert circular_shift(12, 10) == "21"


def test_r1_shift_much_greater_than_length_reverses_longer_number():
    assert circular_shift(12345, 100) == "54321"


def test_r1_shift_greater_than_length_single_digit():
    assert circular_shift(7, 2) == "7"


# R1 / valores-limite de tamanho do número.

def test_r1_single_digit_shift_zero_keeps_value():
    # shift 0 <= len 1 -> s[1:] + s[:1] = "" + "7"
    assert circular_shift(7, 0) == "7"


def test_r1_zero_value_shift_zero():
    # x = 0 -> s = "0"
    assert circular_shift(0, 0) == "0"


def test_r1_zero_value_shift_one():
    assert circular_shift(0, 1) == "0"


def test_r1_zero_value_large_shift():
    assert circular_shift(0, 5) == "0"


# R1 / valor-limite: shift == 0 com número de múltiplos dígitos.

def test_r1_shift_zero_multi_digit_returns_original_order():
    # len 3, shift 0 -> s[3:] + s[:3] = "" + "123"
    assert circular_shift(123, 0) == "123"


def test_r1_shift_zero_two_digits():
    assert circular_shift(12, 0) == "12"


# R1 / entradas com zeros internos e finais (dígitos são tratados como caracteres).

def test_r1_digits_with_zero_inside_shift_1():
    assert circular_shift(105, 1) == "510"


def test_r1_trailing_zero_shift_1():
    assert circular_shift(120, 1) == "012"


def test_r1_trailing_zero_reverse_when_shift_exceeds_length():
    assert circular_shift(120, 5) == "021"


# R1 / entradas negativas: str(x) inclui o sinal '-', que é tratado como caractere.

def test_r1_negative_number_shift_1():
    # s = "-12", len 3 -> s[2:] + s[:2] = "2" + "-1"
    assert circular_shift(-12, 1) == "2-1"


def test_r1_negative_number_shift_equals_length():
    # s = "-12", shift 3 == len -> s[0:] + s[:0] = "-12"
    assert circular_shift(-12, 3) == "-12"


def test_r1_negative_number_shift_greater_than_length_reverses():
    # s = "-12", shift 4 > len 3 -> reverso "21-"
    assert circular_shift(-12, 4) == "21-"


def test_r1_negative_single_digit_reverse():
    # s = "-5", shift 5 > len 2 -> "5-"
    assert circular_shift(-5, 5) == "5-"


# R1 / entradas inválidas: o código não valida tipos, então o comportamento atual é levantar exceção.

def test_r1_invalid_shift_negative_is_not_validated_slice_behavior():
    # shift negativo: shift > len é falso -> s[len - (-1):] + s[:len - (-1)]
    # s = "123", len 3 -> s[4:] + s[:4] = "" + "123"
    assert circular_shift(123, -1) == "123"


def test_r1_invalid_shift_negative_large_magnitude():
    # s = "12", len 2, shift -5 -> s[7:] + s[:7] = "" + "12"
    assert circular_shift(12, -5) == "12"


def test_r1_invalid_shift_none_raises_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, None)


def test_r1_invalid_shift_string_raises_type_error():
    with pytest.raises(TypeError):
        circular_shift(12, "1")


def test_r1_invalid_shift_float_raises_type_error():
    # len(s) - 1.5 gera float e a fatia com float levanta TypeError.
    with pytest.raises(TypeError):
        circular_shift(123, 1.5)


def test_r1_invalid_x_none_raises_type_error_from_str_concat():
    # str(None) = "None" é válido; mas shift 1 de "None" (len 4) -> "e" + "Non"
    assert circular_shift(None, 1) == "eNon"


def test_r1_x_as_string_is_coerced_via_str():
    # str("123") = "123"; shift 1 -> "3" + "12"
    assert circular_shift("123", 1) == "312"


def test_r1_x_as_float_uses_str_representation():
    # str(12.5) = "12.5" (len 4); shift 1 -> "5" + "12."
    assert circular_shift(12.5, 1) == "512."
