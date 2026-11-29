import pytest
from typing import List

from alvo import below_zero


# R1 — Saldo começa em zero e a função retorna True assim que o saldo fica < 0;
# caso contrário retorna False.


def test_r1_docstring_example_no_negative_balance():
    # Exemplo 1 da docstring
    assert below_zero([1, 2, 3]) is False


def test_r1_docstring_example_balance_goes_negative():
    # Exemplo 2 da docstring
    assert below_zero([1, 2, -4, 5]) is True


def test_r1_empty_list_returns_false():
    # Sem operações o saldo permanece em zero, que não é < 0
    assert below_zero([]) is False


def test_r1_single_positive_operation_returns_false():
    assert below_zero([10]) is False


def test_r1_single_negative_operation_returns_true():
    # Primeiro saldo já fica negativo
    assert below_zero([-1]) is True


def test_r1_balance_exactly_zero_returns_false():
    # Limite: saldo == 0 não é "abaixo de zero"
    assert below_zero([5, -5]) is False


def test_r1_balance_one_below_zero_returns_true():
    # Limite: saldo == -1 já é "abaixo de zero"
    assert below_zero([5, -6]) is True


def test_r1_balance_one_above_zero_returns_false():
    # Limite: saldo == 1 não é negativo
    assert below_zero([5, -4]) is False


def test_r1_returns_true_at_first_moment_balance_negative():
    # Early return: a função para na primeira vez que o saldo fica < 0,
    # mesmo que depois o saldo se recupere
    assert below_zero([-1, 100, 100]) is True


def test_r1_dip_then_recover_returns_true():
    # Saldo cai abaixo de zero no meio e se recupera depois; ainda assim True
    assert below_zero([3, -5, 10, 10]) is True


def test_r1_never_negative_long_sequence_returns_false():
    assert below_zero([1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) is False


def test_r1_all_zero_operations_returns_false():
    # Saldo permanece exatamente em zero
    assert below_zero([0, 0, 0]) is False


def test_r1_zero_operations_then_negative_returns_true():
    assert below_zero([0, 0, -1]) is True


def test_r1_negative_only_sequence_returns_true():
    assert below_zero([-3, -2, -1]) is True


def test_r1_negative_crosses_zero_exactly_at_last_operation():
    # Saldo passa de positivo para exatamente zero: não é negativo
    assert below_zero([2, 3, -5]) is False
    # Mesmo caso, mas um passo além de zero: é negativo
    assert below_zero([2, 3, -6]) is True


def test_r1_large_values_no_negative_returns_false():
    assert below_zero([10**9, -(10**9)]) is False


def test_r1_large_values_negative_returns_true():
    assert below_zero([10**9, -(10**9) - 1]) is True


def test_r1_returns_bool_type_true():
    result = below_zero([-1])
    assert isinstance(result, bool)
    assert result is True


def test_r1_returns_bool_type_false():
    result = below_zero([1])
    assert isinstance(result, bool)
    assert result is False


def test_r1_accepts_list_argument_type():
    ops: List[int] = [1, -2]
    assert below_zero(ops) is True


def test_r1_does_not_mutate_input_list():
    ops = [1, 2, -4, 5]
    snapshot = list(ops)
    below_zero(ops)
    assert ops == snapshot


def test_r1_repeated_calls_are_independent():
    # Estado não deve vazar entre chamadas (balance é local)
    assert below_zero([-1]) is True
    assert below_zero([1]) is False
    assert below_zero([-1]) is True


@pytest.mark.parametrize(
    "operations, expected",
    [
        ([1, 2, 3], False),
        ([1, 2, -4, 5], True),
        ([], False),
        ([-1], True),
        ([1, -1], False),
        ([1, -2], True),
        ([0], False),
        ([0, -1], True),
    ],
)
def test_r1_parametrized_behavior(operations, expected):
    assert below_zero(operations) is expected
