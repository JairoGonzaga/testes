"""Testes de regressão para below_zero (HumanEval/3 / HumanEvalFix)."""
import pytest

from alvo import below_zero


# R1 — Saldo inicia em zero; retorna True se em algum ponto o saldo ficar < 0,
# caso contrário False.


# --- Exemplos da docstring ---

def test_r1_docstring_example_all_positive_returns_false():
    assert below_zero([1, 2, 3]) is False


def test_r1_docstring_example_goes_negative_returns_true():
    assert below_zero([1, 2, -4, 5]) is True


# --- Lista vazia: saldo nunca é alterado, permanece 0 (não < 0) ---

def test_r1_empty_list_returns_false():
    assert below_zero([]) is False


# --- Caminho em que o laço nunca entra no if (saldo nunca < 0) ---

def test_r1_only_deposits_returns_false():
    assert below_zero([10, 20, 30]) is False


def test_r1_single_positive_returns_false():
    assert below_zero([5]) is False


# --- Valores-limite do comparador "balance < 0" ---

def test_r1_balance_exactly_zero_returns_false():
    # saldo chega a exatamente 0 — não é < 0
    assert below_zero([5, -5]) is False


def test_r1_balance_zero_then_stays_zero_returns_false():
    assert below_zero([0, 0, 0]) is False


def test_r1_balance_one_above_zero_returns_false():
    assert below_zero([1, -1]) is False


def test_r1_balance_one_below_zero_returns_true():
    # saldo chega a -1 — é < 0
    assert below_zero([1, -2]) is True


def test_r1_first_operation_negative_returns_true():
    # primeiro passo já deixa o saldo negativo
    assert below_zero([-1]) is True


def test_r1_first_operation_zero_returns_false():
    assert below_zero([0]) is False


# --- Retorno antecipado: após ficar negativo, o laço termina com True ---

def test_r1_early_return_ignores_later_operations():
    # após o primeiro ponto negativo, operações seguintes (inclusive grandes
    # depósitos) não alteram o resultado, que já é True
    assert below_zero([-1, 1000, 1000]) is True


def test_r1_negative_then_recovers_still_returns_true():
    assert below_zero([3, -5, 10, 10]) is True


# --- Saldo cruza zero várias vezes; só importa se em algum ponto ficou < 0 ---

def test_r1_oscillates_never_below_zero_returns_false():
    assert below_zero([2, -1, 2, -1, 2, -2]) is False




# --- Sequência acumulada: a condição é sobre o saldo acumulado, não sobre cada op ---

def test_r1_individual_ops_negative_but_cumulative_nonnegative_returns_false():
    # cada operação isolada é negativa, mas o saldo começa em 0 e a primeira op é negativa
    # -> aqui o primeiro saldo já é < 0; use caso com acumulado positivo antes
    assert below_zero([10, -3, -3, -3]) is False


def test_r1_cumulative_balance_triggers_only_at_correct_step():
    # saldo: 4, 1, -2 -> True no 3º passo
    assert below_zero([4, -3, -3]) is True


# --- Valores grandes e pequenos ---

def test_r1_large_positive_values_returns_false():
    assert below_zero([10**9, 10**9]) is False


def test_r1_large_negative_value_returns_true():
    assert below_zero([10**9, -(10**9) - 1]) is True


# --- Entradas inválidas: o código não as trata explicitamente ---
# Como o código faz apenas `balance += op` e `balance < 0`, valores não inteiros
# que suportem essas operações não geram erro; a regra é aplicada normalmente.

def test_r1_float_operations_are_compared_normally():
    assert below_zero([1.5, -2.0]) is True
    assert below_zero([1.5, -1.5]) is False


def test_r1_non_list_iterable_tuple_is_accepted():
    # o código itera sobre qualquer iterável; tupla funciona como lista
    assert below_zero((1, 2, -4, 5)) is True


def test_r1_none_operation_raises_type_error():
    # operação None não é somável com int: comportamento atual é TypeError
    with pytest.raises(TypeError):
        below_zero([1, None])


def test_r1_string_operation_raises_type_error():
    # int + str não é suportado: comportamento atual é TypeError
    with pytest.raises(TypeError):
        below_zero([1, "2"])


def test_r1_none_as_operations_raises_type_error():
    # iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        below_zero(None)
