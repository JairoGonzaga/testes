import pytest
from alvo import count_nums


# R1 — Exemplos da docstring


def test_r1_empty_list_returns_zero():
    # count_nums([]) == 0
    assert count_nums([]) == 0


def test_r1_negative_and_positive_mixed_example():
    # count_nums([-1, 11, -11]) == 1
    # -1 -> signed digits [-1] -> sum -1 (not > 0)
    # 11 -> digits [1, 1] -> sum 2 (> 0)
    # -11 -> signed digits [-1, 1] -> sum 0 (not > 0)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_all_positive_example():
    # count_nums([1, 1, 2]) == 3
    assert count_nums([1, 1, 2]) == 3


# R1 — Regra de sinal: o primeiro dígito de um negativo é negativo


def test_r1_negative_number_first_digit_negative_example_from_spec():
    # -123 -> signed digits -1, 2, 3 -> sum 4 (> 0) -> conta
    assert count_nums([-123]) == 1


def test_r1_negative_number_with_sum_not_positive_is_not_counted():
    # -1 -> signed digits [-1] -> sum -1 (not > 0)
    assert count_nums([-1]) == 0


def test_r1_negative_with_zero_sum_is_not_counted():
    # -11 -> signed digits [-1, 1] -> sum 0 (not > 0)
    assert count_nums([-11]) == 0


def test_r1_negative_with_positive_sum_is_counted():
    # -19 -> signed digits [-1, 9] -> sum 8 (> 0) -> conta
    assert count_nums([-19]) == 1


def test_r1_negative_where_only_first_digit_is_signed():
    # -2 -> signed digits [-2] -> sum -2 (not > 0)
    # Verifica que o sinal se aplica apenas ao primeiro dígito:
    # -21 -> [-2, 1] -> sum -1 (not > 0)
    # -31 -> [-3, 1] -> sum -2 (not > 0)
    # -91 -> [-9, 1] -> sum -8 (not > 0)
    assert count_nums([-2, -21, -31, -91]) == 0


# R1 — Números positivos com soma de dígitos > 0


def test_r1_positive_single_digit_counted():
    # 5 -> sum 5 (> 0)
    assert count_nums([5]) == 1


def test_r1_zero_is_not_counted():
    # 0 -> sum 0 (not > 0)
    assert count_nums([0]) == 0


def test_r1_multiple_zeros_not_counted():
    assert count_nums([0, 0, 0]) == 0


def test_r1_multi_digit_positive_counted():
    # 123 -> sum 6 (> 0)
    assert count_nums([123]) == 1


# R1 — Fronteiras e entradas variadas


def test_r1_mix_of_zero_negative_and_positive():
    # 0 -> não conta
    # -5 -> [-5] sum -5 -> não conta
    # 5 -> sum 5 -> conta
    # -10 -> [-1, 0] sum -1 -> não conta
    # 10 -> sum 1 -> conta
    assert count_nums([0, -5, 5, -10, 10]) == 2


def test_r1_single_negative_with_positive_leading_digit_sum():
    # -100 -> [-1, 0, 0] sum -1 -> não conta
    assert count_nums([-100]) == 0


def test_r1_large_number_positive_sum():
    # 9999 -> sum 36 (> 0)
    assert count_nums([9999]) == 1


def test_r1_large_negative_with_positive_sum():
    # -9999 -> [-9, 9, 9, 9] sum 18 (> 0) -> conta
    assert count_nums([-9999]) == 1


def test_r1_returns_integer_count():
    result = count_nums([1, -1, 2])
    assert isinstance(result, int)
    assert result == 2
