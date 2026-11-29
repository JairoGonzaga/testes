import pytest

from alvo import add


# R1 — Soma de dois números (exemplos da docstring)

def test_r1_docstring_example_2_3():
    assert add(2, 3) == 5


def test_r1_docstring_example_5_7():
    assert add(5, 7) == 12


# R1 — Caminho único: return x + y (sem ramos no código)

def test_r1_positive_integers():
    assert add(10, 20) == 30


def test_r1_zero_as_left_operand():
    assert add(0, 7) == 7


def test_r1_zero_as_right_operand():
    assert add(7, 0) == 7


def test_r1_both_zero():
    assert add(0, 0) == 0


def test_r1_negative_left_operand():
    assert add(-4, 9) == 5


def test_r1_negative_right_operand():
    assert add(9, -4) == 5


def test_r1_both_negative():
    assert add(-3, -8) == -11


def test_r1_negative_result():
    assert add(3, -10) == -7


def test_r1_cancelling_values_produce_zero():
    assert add(5, -5) == 0


def test_r1_commutativity():
    assert add(13, 29) == add(29, 13) == 42


def test_r1_identity_element():
    assert add(123456, 0) == 123456


def test_r1_large_integers_no_overflow():
    big = 10**30
    assert add(big, big) == 2 * big


def test_r1_large_integer_with_negative():
    big = 10**30
    assert add(big, -big) == 0


def test_r1_large_integer_sum_exact():
    assert add(2**63 - 1, 1) == 2**63


def test_r1_result_type_is_int():
    assert isinstance(add(2, 3), int)


# R1 — Entradas não inteiras: o código apenas aplica "+", sem validação

def test_r1_float_inputs_are_added_without_validation():
    assert add(1.5, 2.25) == 3.75


def test_r1_int_and_float_mixed():
    assert add(2, 0.5) == 2.5


def test_r1_string_inputs_are_concatenated():
    assert add("ab", "cd") == "abcd"


def test_r1_list_inputs_are_concatenated():
    assert add([1, 2], [3]) == [1, 2, 3]


def test_r1_tuple_inputs_are_concatenated():
    assert add((1,), (2, 3)) == (1, 2, 3)


def test_r1_bool_inputs_are_summed_as_integers():
    assert add(True, True) == 2


def test_r1_none_left_operand_raises_type_error():
    with pytest.raises(TypeError):
        add(None, 1)


def test_r1_none_right_operand_raises_type_error():
    with pytest.raises(TypeError):
        add(1, None)


def test_r1_string_and_int_raises_type_error():
    with pytest.raises(TypeError):
        add("2", 3)


def test_r1_int_and_string_raises_type_error():
    with pytest.raises(TypeError):
        add(2, "3")


def test_r1_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        add(1)


def test_r1_no_arguments_raises_type_error():
    with pytest.raises(TypeError):
        add()


def test_r1_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        add(1, 2, 3)
