import pytest

from alvo import change_base


# R1 — Conversão de base (exemplos da docstring)

def test_r1_docstring_example_8_base_3():
    assert change_base(8, 3) == "22"


def test_r1_docstring_example_8_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_docstring_example_7_base_2():
    assert change_base(7, 2) == "111"


# R1 — Caminho do laço: x == 0 não entra no while e retorna string vazia

def test_r1_zero_returns_empty_string():
    assert change_base(0, 2) == ""


def test_r1_zero_returns_empty_string_any_base():
    assert change_base(0, 10) == ""


# R1 — Limite inferior do laço: x == 1 entra uma vez e sai

def test_r1_one_base_2():
    assert change_base(1, 2) == "1"


def test_r1_one_base_3():
    assert change_base(1, 3) == "1"


# R1 — Limite x == base (resto zero após uma divisão)

def test_r1_equal_to_base_returns_10():
    assert change_base(2, 2) == "10"


def test_r1_equal_to_base_base_3():
    assert change_base(3, 3) == "10"


# R1 — Limite x == base - 1 (um único dígito)

def test_r1_base_minus_one_is_single_digit():
    assert change_base(1, 2) == "1"
    assert change_base(2, 3) == "2"


def test_r1_base_minus_one_base_10():
    assert change_base(9, 10) == "9"


# R1 — Limite x == base^k e base^k - 1 (fronteira de número de dígitos)

def test_r1_power_of_base_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_power_minus_one_base_2():
    assert change_base(7, 2) == "111"


def test_r1_power_of_base_base_3():
    assert change_base(9, 3) == "100"


def test_r1_power_minus_one_base_3():
    assert change_base(8, 3) == "22"


# R1 — Bases menores que 10 (intervalo documentado)

def test_r1_base_2_binary():
    assert change_base(10, 2) == "1010"


def test_r1_base_3_ternary():
    assert change_base(10, 3) == "101"


def test_r1_base_4():
    assert change_base(10, 4) == "22"


def test_r1_base_5():
    assert change_base(10, 5) == "20"


def test_r1_base_6():
    assert change_base(10, 6) == "14"


def test_r1_base_7():
    assert change_base(10, 7) == "13"


def test_r1_base_8_octal():
    assert change_base(10, 8) == "12"


def test_r1_base_9():
    assert change_base(10, 9) == "11"


# R1 — Base 10 (limite superior do intervalo documentado)

def test_r1_base_10_identity():
    assert change_base(42, 10) == "42"


def test_r1_base_10_zero():
    assert change_base(0, 10) == ""


# R1 — Números maiores (laço com múltiplas iterações)

def test_r1_large_number_base_2():
    assert change_base(1023, 2) == "1111111111"


def test_r1_large_number_base_8():
    assert change_base(511, 8) == "777"


def test_r1_multi_iteration_base_5():
    assert change_base(125, 5) == "1000"


# R1 — Preservação da ordem dos dígitos (ret = str(...) + ret)

def test_r1_digit_order_is_most_significant_first():
    assert change_base(6, 2) == "110"
    assert change_base(13, 2) == "1101"


# R1 — Tipo de retorno (sempre str)

def test_r1_returns_string_type():
    assert isinstance(change_base(8, 3), str)
    assert isinstance(change_base(0, 2), str)


# R1 — Entradas inválidas: base 1 causa laço infinito com x > 0 (não testado)
# Base 0 causa ZeroDivisionError no operador % (comportamento atual)

def test_r1_base_zero_raises_zero_division():
    with pytest.raises(ZeroDivisionError):
        change_base(5, 0)


def test_r1_base_zero_with_zero_x_returns_empty():
    # Com x == 0 o laço não executa, portanto não há divisão por zero
    assert change_base(0, 0) == ""


# R1 — Entrada negativa: x < 0 não entra no laço (while x > 0) e retorna ""

def test_r1_negative_x_returns_empty_string():
    assert change_base(-1, 2) == ""


def test_r1_negative_x_large_returns_empty_string():
    assert change_base(-100, 10) == ""


def test_r1_negative_x_with_base_3_returns_empty_string():
    assert change_base(-8, 3) == ""
