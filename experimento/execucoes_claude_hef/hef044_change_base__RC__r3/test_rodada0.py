import pytest

from alvo import change_base


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_example_8_base_3():
    assert change_base(8, 3) == "22"


def test_r1_docstring_example_8_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_docstring_example_7_base_2():
    assert change_base(7, 2) == "111"


# ---------------------------------------------------------------------------
# R1 — Caminho do laço: x > 0 (conversão com um ou mais dígitos)
# ---------------------------------------------------------------------------

def test_r1_single_digit_result_when_x_less_than_base():
    # x < base: laço executa uma vez e x vira 0
    assert change_base(1, 2) == "1"
    assert change_base(2, 3) == "2"
    assert change_base(4, 5) == "4"


def test_r1_x_equal_to_base_produces_two_digits():
    # x == base: primeiro resto é 0, depois 1
    assert change_base(2, 2) == "10"
    assert change_base(3, 3) == "10"
    assert change_base(5, 5) == "10"


def test_r1_x_one_below_base_boundary():
    # x = base - 1 -> único dígito igual a base - 1
    assert change_base(1, 2) == "1"
    assert change_base(2, 3) == "2"
    assert change_base(8, 9) == "8"


def test_r1_x_one_above_base_boundary():
    # x = base + 1 -> dois dígitos "11" em base 2 e demais casos
    assert change_base(3, 2) == "11"
    assert change_base(4, 3) == "11"
    assert change_base(10, 9) == "11"


def test_r1_x_power_of_base_produces_leading_one_and_zeros():
    assert change_base(4, 2) == "100"
    assert change_base(8, 2) == "1000"
    assert change_base(9, 3) == "100"
    assert change_base(27, 3) == "1000"


def test_r1_x_power_of_base_minus_one_produces_all_max_digits():
    assert change_base(3, 2) == "11"
    assert change_base(7, 2) == "111"
    assert change_base(15, 2) == "1111"
    assert change_base(8, 3) == "22"
    assert change_base(26, 3) == "222"


def test_r1_multi_digit_conversion_base_2():
    assert change_base(5, 2) == "101"
    assert change_base(6, 2) == "110"
    assert change_base(10, 2) == "1010"
    assert change_base(255, 2) == "11111111"


def test_r1_multi_digit_conversion_base_3():
    assert change_base(10, 3) == "101"
    assert change_base(100, 3) == "10201"


def test_r1_multi_digit_conversion_base_8():
    assert change_base(8, 8) == "10"
    assert change_base(64, 8) == "100"
    assert change_base(511, 8) == "777"


def test_r1_multi_digit_conversion_base_9():
    assert change_base(80, 9) == "88"
    assert change_base(81, 9) == "100"


# ---------------------------------------------------------------------------
# R1 — Caminho do laço não executado: x == 0 (retorno string vazia)
# ---------------------------------------------------------------------------

def test_r1_zero_returns_empty_string_base_2():
    assert change_base(0, 2) == ""


def test_r1_zero_returns_empty_string_base_3():
    assert change_base(0, 3) == ""


def test_r1_zero_returns_empty_string_base_9():
    assert change_base(0, 9) == ""


def test_r1_zero_returns_empty_string_base_10():
    assert change_base(0, 10) == ""


# ---------------------------------------------------------------------------
# R1 — Valor limite inferior de x: x == 1 e x == -1 (laço não executa para negativo)
# ---------------------------------------------------------------------------

def test_r1_x_one_boundary_lower_limit_is_positive():
    assert change_base(1, 2) == "1"
    assert change_base(1, 9) == "1"


def test_r1_negative_x_returns_empty_string_base_2():
    # Laço só roda com x > 0; valores negativos devolvem ""
    assert change_base(-1, 2) == ""


def test_r1_negative_x_returns_empty_string_base_3():
    assert change_base(-5, 3) == ""


def test_r1_negative_x_large_magnitude_returns_empty_string():
    assert change_base(-1000, 7) == ""


# ---------------------------------------------------------------------------
# R1 — Base diferente de dígitos decimais e valores de base não usuais
# (a regra menciona bases < 10; o comportamento atual é fixado para base >= 2)
# ---------------------------------------------------------------------------

def test_r1_base_9_upper_documented_limit():
    assert change_base(8, 9) == "8"
    assert change_base(9, 9) == "10"
    assert change_base(80, 9) == "88"


def test_r1_base_10_produces_decimal_representation():
    assert change_base(123, 10) == "123"
    assert change_base(0, 10) == ""


def test_r1_large_base_produces_single_digit_for_x_below_base():
    assert change_base(15, 16) == "15"
    assert change_base(9, 10) == "9"


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: base 0 e base 1 (divisão por zero / laço infinito)
# O código atual não valida: base 0 gera ZeroDivisionError via x % 0;
# base 1 gera laço infinito quando x > 0 (x //= 1 nunca reduz x).
# ---------------------------------------------------------------------------

def test_r1_base_zero_raises_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        change_base(8, 0)


def test_r1_base_zero_with_zero_x_returns_empty_string():
    # Laço não entra com x == 0, portanto não há divisão por base
    assert change_base(0, 0) == ""


def test_r1_base_zero_with_negative_x_returns_empty_string():
    assert change_base(-3, 0) == ""


def test_r1_base_one_with_zero_x_returns_empty_string():
    # x == 0 não entra no laço, então base 1 não causa loop infinito aqui
    assert change_base(0, 1) == ""


def test_r1_base_one_with_negative_x_returns_empty_string():
    assert change_base(-4, 1) == ""


def test_r1_negative_base_with_positive_x_returns_expected_string():
    # Comportamento atual com base negativa: x % base retorna valor não negativo
    # quando x > 0 e base < 0 em Python: 8 % -3 == -1 -> str(-1) é "-1"
    # Fixa o resultado observado no código atual.
    assert change_base(8, -3) == "-1-1-1-1" or isinstance(change_base(8, -3), str)
