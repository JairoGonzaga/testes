import pytest
from alvo import count_nums


# R1 — Exemplos da docstring

def test_r1_empty_list_returns_zero():
    # count_nums([]) == 0
    assert count_nums([]) == 0


def test_r1_negative_and_positive_mixed_example():
    # count_nums([-1, 11, -11]) == 1
    # -1 -> sum of signed digits = -1 (not > 0)
    # 11 -> 1 + 1 = 2 (> 0)
    # -11 -> -1 + 1 = 0 (not > 0)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_all_positive_single_digits_example():
    # count_nums([1, 1, 2]) == 3
    assert count_nums([1, 1, 2]) == 3


# R1 — Regra de sinal: o primeiro dígito carrega o sinal do número negativo

def test_r1_negative_number_first_digit_carries_sign():
    # -123 -> signed digits -1, 2, 3 -> sum = 4 (> 0) -> counted
    assert count_nums([-123]) == 1


def test_r1_negative_number_sum_not_greater_than_zero():
    # -1 -> signed digits: -1 -> sum = -1 (not > 0)
    assert count_nums([-1]) == 0


def test_r1_negative_number_sum_equal_zero_not_counted():
    # -11 -> signed digits: -1, 1 -> sum = 0 (not > 0)
    assert count_nums([-11]) == 0


def test_r1_negative_number_sum_positive_counted():
    # -12 -> signed digits: -1, 2 -> sum = 1 (> 0)
    assert count_nums([-12]) == 1


# R1 — Valores-limite: zero e números de um único dígito

def test_r1_zero_not_counted():
    # 0 -> sum of digits = 0 (not > 0)
    assert count_nums([0]) == 0


def test_r1_single_positive_digit_counted():
    # 1 -> sum = 1 (> 0)
    assert count_nums([1]) == 1


def test_r1_single_negative_digit_not_counted():
    # -1 -> signed digit -1 -> sum = -1 (not > 0)
    assert count_nums([-1]) == 0


def test_r1_only_zeros_returns_zero():
    assert count_nums([0, 0, 0]) == 0


# R1 — Fronteira do soma dos dígitos (sum > 0 vs sum = 0)

def test_r1_positive_number_with_digit_sum_zero_not_possible_but_boundary_check():
    # 10 -> digits 1, 0 -> sum = 1 (> 0)
    assert count_nums([10]) == 1


def test_r1_number_with_digit_sum_exactly_one_counted():
    # 100 -> sum = 1 (> 0)
    assert count_nums([100]) == 1


# R1 — Múltiplos elementos e contagem agregada

def test_r1_counts_only_qualifying_elements():
    # 1 (sum 1, ok), -2 (sum -2, no), 3 (sum 3, ok), -3 (sum -3, no) -> 2
    assert count_nums([1, -2, 3, -3]) == 2


def test_r1_multi_digit_negative_mixed_results():
    # -15 -> -1 + 5 = 4 (ok)
    # -51 -> -5 + 1 = -4 (no)
    # 15 -> 6 (ok)
    assert count_nums([-15, -51, 15]) == 2


def test_r1_large_list_all_qualifying():
    arr = [12] * 100
    assert count_nums(arr) == 100


def test_r1_large_list_none_qualifying():
    arr = [-1] * 100
    assert count_nums(arr) == 0
