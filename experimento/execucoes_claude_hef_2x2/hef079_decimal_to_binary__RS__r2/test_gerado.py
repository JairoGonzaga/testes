import pytest
from alvo import decimal_to_binary


# R1 - Formato: prefixo "db", corpo binário, sufixo "db"

def test_r1_example_15_returns_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_example_32_returns_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_result_is_string():
    assert isinstance(decimal_to_binary(5), str)


def test_r1_result_starts_with_db():
    assert decimal_to_binary(7).startswith("db")


def test_r1_result_ends_with_db():
    assert decimal_to_binary(7).endswith("db")


def test_r1_body_contains_only_0_and_1():
    body = decimal_to_binary(123456)[2:-2]
    assert set(body) <= {"0", "1"}


def test_r1_length_is_binary_digits_plus_four():
    # bin(5) = '0b101' -> 3 dígitos + 4 caracteres de 'db'
    assert len(decimal_to_binary(5)) == 3 + 4


# R1 - Valores-limite do corpo binário

def test_r1_zero_returns_db0db():
    # bin(0)[2:] == '0'
    assert decimal_to_binary(0) == "db0db"


def test_r1_one_returns_db1db():
    assert decimal_to_binary(1) == "db1db"


def test_r1_two_returns_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_power_of_two_minus_one_all_ones():
    # 2**n - 1 gera n dígitos '1'
    assert decimal_to_binary(255) == "db11111111db"


def test_r1_power_of_two_has_single_one_followed_by_zeros():
    assert decimal_to_binary(256) == "db100000000db"


def test_r1_just_below_power_of_two():
    assert decimal_to_binary(127) == "db1111111db"


def test_r1_just_above_power_of_two():
    assert decimal_to_binary(129) == "db10000001db"


def test_r1_three_returns_db11db():
    assert decimal_to_binary(3) == "db11db"


def test_r1_four_returns_db100db():
    assert decimal_to_binary(4) == "db100db"


def test_r1_large_value():
    assert decimal_to_binary(1023) == "db1111111111db"


# R1 - Entradas fora do domínio esperado (comportamento atual de bin())

def test_r1_negative_number_uses_minus_sign_from_bin():
    # bin(-5) == '-0b101'; [2:] -> 'b101'; resultado atual é "dbb101db"
    assert decimal_to_binary(-5) == "dbb101db"


def test_r1_negative_one_current_behavior():
    # bin(-1) == '-0b1'; [2:] -> 'b1'
    assert decimal_to_binary(-1) == "dbb1db"


def test_r1_float_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(3.5)


def test_r1_string_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(None)


def test_r1_bool_true_behaves_as_int_one():
    # bool é subclasse de int: bin(True) == '0b1'
    assert decimal_to_binary(True) == "db1db"


def test_r1_bool_false_behaves_as_int_zero():
    assert decimal_to_binary(False) == "db0db"
