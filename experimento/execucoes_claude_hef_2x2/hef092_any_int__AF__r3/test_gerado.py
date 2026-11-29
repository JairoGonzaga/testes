import pytest
from alvo import any_int


# R1 — Retorna True se um dos números for igual à soma dos outros dois
#      e todos os números forem inteiros; caso contrário, False.

# --- Exemplos da docstring ---

def test_r1_exemplo_5_2_7_true():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_3_2_2_false():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_3_neg2_1_true():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_nao_inteiros_false():
    assert any_int(3.6, -2.2, 2) is False


# --- Casos em que um dos números é a soma dos outros dois (posição) ---

def test_r1_soma_na_primeira_posicao_true():
    # x = y + z
    assert any_int(5, 2, 3) is True


def test_r1_soma_na_segunda_posicao_true():
    # y = x + z
    assert any_int(2, 5, 3) is True


def test_r1_soma_na_terceira_posicao_true():
    # z = x + y
    assert any_int(2, 3, 5) is True


# --- Casos em que nenhum número é a soma dos outros dois ---

def test_r1_nenhuma_soma_false():
    assert any_int(1, 2, 4) is False


def test_r1_todos_diferentes_sem_soma_false():
    assert any_int(10, 20, 40) is False


# --- Valores-limite e casos especiais com zero ---

def test_r1_zeros_true():
    # 0 == 0 + 0
    assert any_int(0, 0, 0) is True


def test_r1_zero_como_soma_de_dois_opostos_true():
    # 0 == 5 + (-5)
    assert any_int(0, 5, -5) is True


def test_r1_negativos_soma_true():
    # -3 == -1 + (-2)
    assert any_int(-3, -1, -2) is True


def test_r1_negativos_sem_soma_false():
    assert any_int(-1, -2, -4) is False


def test_r1_inteiros_grandes_true():
    assert any_int(10**12, 10**12 - 1, 1) is True


# --- Entradas não inteiras (devem retornar False, mesmo que a soma bata) ---

def test_r1_float_inteiro_soma_correta_false():
    # Mesmo com valor numérico inteiro (2.0), o tipo não é inteiro.
    assert any_int(5.0, 2, 3) is False


def test_r1_float_na_posicao_y_false():
    assert any_int(2, 5.0, 3) is False


def test_r1_float_na_posicao_z_false():
    assert any_int(2, 3, 5.0) is False


def test_r1_todos_floats_false():
    assert any_int(1.0, 2.0, 3.0) is False


def test_r1_fracionario_que_soma_false():
    # 0.5 + 0.5 == 1, mas não são inteiros.
    assert any_int(1, 0.5, 0.5) is False


def test_r1_float_nao_inteiro_false():
    assert any_int(3.6, -2.2, 2) is False
