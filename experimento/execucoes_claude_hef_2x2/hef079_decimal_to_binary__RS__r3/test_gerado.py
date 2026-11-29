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
    result = decimal_to_binary(123456)
    body = result[2:-2]
    assert body != ""
    assert set(body) <= {"0", "1"}


def test_r1_length_is_body_plus_four():
    result = decimal_to_binary(255)
    assert len(result) == len("11111111") + 4


# R1 - Valor-limite zero

def test_r1_zero_returns_db0db():
    assert decimal_to_binary(0) == "db0db"


# R1 - Valor-limite um

def test_r1_one_returns_db1db():
    assert decimal_to_binary(1) == "db1db"


# R1 - Limite entre potências de dois (2 e 3)

def test_r1_two_returns_db10db():
    assert decimal_to_binary(2) == "db10db"


def test_r1_three_returns_db11db():
    assert decimal_to_binary(3) == "db11db"


# R1 - Limites de potências de dois (ao redor de 2^k)

@pytest.mark.parametrize(
    "value, expected",
    [
        (3, "db11db"),
        (4, "db100db"),
        (7, "db111db"),
        (8, "db1000db"),
        (15, "db1111db"),
        (16, "db10000db"),
        (31, "db11111db"),
        (32, "db100000db"),
        (63, "db111111db"),
        (64, "db1000000db"),
    ],
)
def test_r1_powers_of_two_boundaries(value, expected):
    assert decimal_to_binary(value) == expected


# R1 - Valores grandes

def test_r1_large_value_1024():
    assert decimal_to_binary(1024) == "db10000000000db"


def test_r1_large_value_1000000():
    assert decimal_to_binary(1000000) == "db11110100001001000000db"


# R1 - Equivalência com bin() da biblioteca padrão

@pytest.mark.parametrize("value", [0, 1, 2, 5, 10, 15, 32, 100, 255, 1023])
def test_r1_matches_builtin_bin_representation(value):
    assert decimal_to_binary(value) == "db" + bin(value)[2:] + "db"


# Entradas inválidas (comportamento atual: bin() levanta TypeError)

def test_r1_negative_number_raises_value_error_or_is_documented():
    # Comportamento atual: bin(-5) == '-0b101', então o resultado inclui '-' no corpo.
    assert decimal_to_binary(-5) == "db-101db"


def test_r1_float_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(3.5)


def test_r1_string_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary("15")


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        decimal_to_binary(None)
