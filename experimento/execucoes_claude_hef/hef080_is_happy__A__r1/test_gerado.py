import pytest
from alvo import is_happy


# R1 — Uma string é "happy" se seu comprimento for pelo menos 3
# e cada 3 letras consecutivas forem distintas.

# --- R1: comprimento mínimo (fronteira 2 / 3) ---

def test_r1_length_zero_is_not_happy():
    assert is_happy("") is False


def test_r1_length_one_is_not_happy():
    # Exemplo da docstring: is_happy(a) => False
    assert is_happy("a") is False


def test_r1_length_two_is_not_happy():
    # Exemplo da docstring: is_happy(aa) => False
    assert is_happy("aa") is False


def test_r1_length_two_distinct_is_not_happy():
    # Comprimento 2 é insuficiente mesmo com letras diferentes
    assert is_happy("ab") is False


def test_r1_length_three_distinct_is_happy():
    # Fronteira inferior válida: comprimento 3 com 3 letras distintas
    # Exemplo da docstring: is_happy(adb) => True
    assert is_happy("adb") is True


# --- R1: cada janela de 3 letras consecutivas deve ter letras distintas ---

def test_r1_length_three_repeated_is_not_happy():
    # Exemplo da docstring: is_happy(xyy) => False
    assert is_happy("xyy") is False


def test_r1_length_three_all_equal_is_not_happy():
    assert is_happy("aaa") is False


def test_r1_first_and_third_equal_is_not_happy():
    # Janela "aba": letras 1 e 3 iguais, portanto não distintas
    assert is_happy("aba") is False


def test_r1_longer_all_windows_distinct_is_happy():
    # Exemplo da docstring: is_happy(abcd) => True
    assert is_happy("abcd") is True


def test_r1_repeat_in_non_adjacent_window_is_not_happy():
    # Janelas: "abc" ok, "bca" ok, "cab" ok, "abc" ok -> happy
    # Mas aqui: "abcb" -> janela "bcb" tem repetição
    assert is_happy("abcb") is False


def test_r1_repeat_separated_by_two_is_happy():
    # "abab" -> janelas "aba" (repete), portanto False; mas
    # "abcabc" tem todas as janelas de 3 distintas
    assert is_happy("abcabc") is True


def test_r1_violation_in_last_window_is_not_happy():
    # Primeiras janelas ok ("abc", "bcd"), última "cdd" falha
    assert is_happy("abcdd") is False


def test_r1_violation_in_first_window_is_not_happy():
    # Primeira janela "aab" falha
    assert is_happy("aabcd") is False


# --- R1: exemplo da docstring com quatro letras em pares repetidos ---

def test_r1_pairs_repeated_is_not_happy():
    # Exemplo da docstring: is_happy(aabb) => False
    assert is_happy("aabb") is False
