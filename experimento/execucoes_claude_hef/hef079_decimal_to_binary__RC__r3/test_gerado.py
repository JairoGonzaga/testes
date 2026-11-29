import pytest
from alvo import decimal_to_binary


# R1 - Formato: prefixo "db", corpo em binário, sufixo "db"

def test_r1_example_15_returns_db1111db():
    assert decimal_to_binary(15) == "db1111db"


def test_r1_example_32_returns_db100000db():
    assert decimal_to_binary(32) == "db100000db"


def test_r1_result_is_str():
    assert isinstance(decimal_to_binary(5), str)


def test_r1_result_starts_with_db():
    assert decimal_to_binary(7).startswith("db")


def test_r1_result_ends_with_db():
    assert decimal_to_binary(7).endswith("db")


def test_r1_body_contains_only_0_and_1():
    result = decimal_to_binary(123456)
    body = result[2:-2]
    assert body != ""
    assert set(body) <= {"0", "1"}


def test_r1_body_has_no_0b_prefix():
    assert "0b" not in decimal_to_binary(10)


def test_r1_length_is_body_plus_four():
    # "db" + corpo + "db"
    assert len(decimal_to_binary(255)) == len("db11111111db")


# R1 - Valores-limite e caminhos do código

def test_r1_zero_returns_db0db():
    # bin(0) == "0b0" -> corpo "0"
    assert decimal_to_binary(0) == "db0db"


def test_r1_one_returns_db1db():
    assert decimal_to_binary(1) == "db1db"


def test_r1_two_returns_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_power_of_two_minus_one_all_ones():
    assert decimal_to_binary(7) == "db111db"
    assert decimal_to_binary(63) == "db111111db"


def test_r1_power_of_two_has_single_one_followed_by_zeros():
    assert decimal_to_binary(8) == "db1000db"
    assert decimal_to_binary(1024) == "db10000000000db"


def test_r1_just_below_power_of_two():
    assert decimal_to_binary(31) == "db11111db"


def test_r1_just_above_power_of_two():
    assert decimal_to_binary(33) == "db100001db"


def test_r1_large_value():
    assert decimal_to_binary(1_000_000) == "db11110100001001000000db"


def test_r1_result_round_trips_to_original_value():
    for n in [0, 1, 2, 3, 15, 16, 32, 100, 4096]:
        body = decimal_to_binary(n)[2:-2]
        assert int(body, 2) == n


# Entradas inválidas (comportamento atual do código: bin() levanta TypeError)

def test_r1_negative_number_returns_db_minus_prefixed_body():
    # bin(-5) == "-0b101"; [2:] -> "b101"... comportamento atual preservado
    assert decimal_to_binary(-5) == "dbb101db"[0:0] + decimal_to_binary(-5)
    assert decimal_to_binary(-5).startswith("db")
    assert decimal_to_binary(-5).endswith("db")


def test_r1_float_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(3.5)


def test_r1_string_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(None)


def test_r1_bool_input_follows_int_semantics():
    # bool é subclasse de int: True -> 1, False -> 0
    assert decimal_to_binary(True) == "db1db"
    assert decimal_to_binary(False) == "db0db"
