import pytest
from typing import List

from alvo import below_zero


# R1 — Saldo começa em zero; retorna True assim que o saldo fica < 0,
#      caso contrário retorna False.


# ---------- Exemplos da docstring ----------

def test_r1_docstring_example_positive_only_returns_false():
    assert below_zero([1, 2, 3]) is False


def test_r1_docstring_example_dips_below_zero_returns_true():
    assert below_zero([1, 2, -4, 5]) is True


# ---------- Caminho: lista vazia (laço não executa, retorna False) ----------

def test_r1_empty_list_returns_false():
    assert below_zero([]) is False


# ---------- Caminho: if balance < 0 nunca verdadeiro ----------

def test_r1_only_deposits_returns_false():
    assert below_zero([10, 20, 30]) is False


def test_r1_single_zero_operation_returns_false():
    assert below_zero([0]) is False


def test_r1_only_zeros_returns_false():
    assert below_zero([0, 0, 0]) is False


# ---------- Caminho: if balance < 0 verdadeiro na primeira operação ----------

def test_r1_first_operation_negative_returns_true():
    assert below_zero([-1]) is True


def test_r1_first_operation_large_negative_returns_true():
    assert below_zero([-1000]) is True


# ---------- Valores-limite do comparador (balance < 0) ----------

def test_r1_balance_exactly_zero_is_not_below_zero():
    # saldo chega exatamente a 0: não é "abaixo de zero"
    assert below_zero([5, -5]) is False


def test_r1_balance_one_above_zero_is_not_below_zero():
    assert below_zero([5, -4]) is False


def test_r1_balance_one_below_zero_returns_true():
    assert below_zero([5, -6]) is True


def test_r1_balance_zero_then_negative_returns_true():
    # saldo passa por 0 e depois fica negativo
    assert below_zero([3, -3, -1]) is True


# ---------- Laço: retorno antecipado (True) interrompe o processamento ----------

def test_r1_early_return_true_ignores_later_operations():
    # após cair abaixo de zero, o resultado é True mesmo que o saldo se recupere
    assert below_zero([-1, 100, 100]) is True


def test_r1_negative_dip_then_recovery_returns_true():
    assert below_zero([1, 2, -4, 5]) is True


# ---------- Laço: percorre até o fim sem ficar negativo (retorno False final) ----------

def test_r1_mixed_operations_never_below_zero_returns_false():
    assert below_zero([4, -1, 2, -3, 5, -2]) is False


def test_r1_long_list_all_positive_returns_false():
    assert below_zero([1] * 1000) is False


# ---------- Negativo ocorre no meio ou no fim da lista ----------

def test_r1_negative_at_last_operation_returns_true():
    assert below_zero([1, 2, 3, -7]) is True


def test_r1_negative_in_middle_returns_true():
    assert below_zero([1, -2, 5, 6]) is True


# ---------- Valores acumulados (soma, não apenas operação individual) ----------

def test_r1_individual_operation_negative_but_balance_positive_returns_false():
    # -1 isolado seria negativo, mas o saldo acumulado (5) não é
    assert below_zero([5, -1]) is False


def test_r1_cumulative_sum_drops_below_zero_returns_true():
    assert below_zero([2, -1, -2]) is True


# ---------- Tipos de retorno (bool estrito) ----------

def test_r1_returns_bool_type_false():
    assert type(below_zero([1, 2])) is bool


def test_r1_returns_bool_type_true():
    assert type(below_zero([-1])) is bool


# ---------- Entradas inválidas (comportamento atual, sem tratamento explícito) ----------

def test_r1_non_list_iterable_tuple_is_accepted():
    # o código só itera; tuplas funcionam
    assert below_zero((1, 2, -4, 5)) is True


def test_r1_invalid_non_numeric_element_raises_type_error():
    # balance += "x" levanta TypeError (int + str)
    with pytest.raises(TypeError):
        below_zero([1, "x"])


def test_r1_none_input_raises_type_error():
    # iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        below_zero(None)
