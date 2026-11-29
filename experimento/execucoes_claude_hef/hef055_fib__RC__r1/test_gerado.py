"""Testes de regressão para fib (HumanEval/55 - HumanEvalFix)."""

import pytest

from alvo import fib


# R1 - valores da docstring
def test_r1_docstring_fib_10_returns_55():
    assert fib(10) == 55


def test_r1_docstring_fib_1_returns_1():
    assert fib(1) == 1


def test_r1_docstring_fib_8_returns_21():
    assert fib(8) == 21


# R1 - caminho de caso base n == 0
def test_r1_base_case_zero_returns_0():
    assert fib(0) == 0


# R1 - caminho de caso base n == 1 (limite superior do caso base)
def test_r1_base_case_one_returns_1():
    assert fib(1) == 1


# R1 - caminho recursivo (n >= 2): limite inferior da recursão
def test_r1_recursive_path_n_equals_2_returns_1():
    assert fib(2) == 1


def test_r1_recursive_path_n_equals_3_returns_2():
    assert fib(3) == 2


def test_r1_recursive_path_n_equals_4_returns_3():
    assert fib(4) == 3


def test_r1_recursive_path_n_equals_5_returns_5():
    assert fib(5) == 5


def test_r1_recursive_path_n_equals_6_returns_8():
    assert fib(6) == 8


def test_r1_recursive_path_n_equals_7_returns_13():
    assert fib(7) == 13


def test_r1_recursive_path_n_equals_9_returns_34():
    assert fib(9) == 34


def test_r1_recursive_path_n_equals_12_returns_144():
    assert fib(12) == 144


# R1 - sequência completa de 0 a 15 (fixa todo o comportamento do intervalo)
@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (7, 13),
        (8, 21),
        (9, 34),
        (10, 55),
        (11, 89),
        (12, 144),
        (13, 233),
        (14, 377),
        (15, 610),
    ],
)
def test_r1_sequence_values_0_to_15(n, esperado):
    assert fib(n) == esperado


# R1 - verifica a relação de recorrência F(n) = F(n-1) + F(n-2) para n >= 2
@pytest.mark.parametrize("n", [2, 3, 4, 5, 10, 15])
def test_r1_recurrence_relation_holds(n):
    assert fib(n) == fib(n - 1) + fib(n - 2)


# R1 - entradas negativas: o código não as trata explicitamente; fixa o
# comportamento atual (recursão sem caso base para n < 0 leva a RecursionError)
def test_r1_negative_input_raises_recursion_error():
    with pytest.raises(RecursionError):
        fib(-1)


# R1 - entrada não inteira: o código compara com 0 e 1 e subtrai 1 e 2;
# para floats inteiros (ex.: 5.0) o resultado coincide com o inteiro
def test_r1_float_integer_input_returns_same_as_int():
    assert fib(5.0) == fib(5) == 5


# R1 - entrada não inteira com parte fracionária nunca atinge 0 ou 1
# e leva a RecursionError
def test_r1_fractional_input_raises_recursion_error():
    with pytest.raises(RecursionError):
        fib(2.5)
