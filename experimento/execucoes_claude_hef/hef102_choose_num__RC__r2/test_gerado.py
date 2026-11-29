import pytest
from alvo import choose_num


# R1 — Retorna o maior inteiro par em [x, y] (inclusive); se não houver, retorna -1.
# Caminhos do código:
#   C1: x > y                      -> -1
#   C2: y % 2 == 0                 -> y
#   C3: x == y (y ímpar)           -> -1
#   C4: caso geral (y ímpar)       -> y - 1


# ---------- Exemplos da docstring ----------

def test_r1_exemplo_docstring_12_15_retorna_14():
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_13_12_retorna_menos_1():
    assert choose_num(13, 12) == -1


# ---------- C1: x > y ----------

def test_r1_c1_x_maior_que_y_retorna_menos_1():
    assert choose_num(10, 5) == -1


def test_r1_c1_limite_x_igual_y_menos_1_nao_entra_em_c1():
    # x == y não satisfaz x > y; limite do lado "não maior"
    assert choose_num(7, 7) == -1


def test_r1_c1_limite_x_um_acima_de_y_retorna_menos_1():
    # x = y + 1 satisfaz x > y: limite do lado "maior"
    assert choose_num(8, 7) == -1


def test_r1_c1_x_muito_maior_que_y_retorna_menos_1():
    assert choose_num(100, 2) == -1


# ---------- C2: y % 2 == 0 (y par retorna y) ----------

def test_r1_c2_y_par_retorna_y():
    assert choose_num(1, 4) == 4


def test_r1_c2_y_par_igual_x_retorna_y():
    assert choose_num(4, 4) == 4


def test_r1_c2_y_zero_retorna_zero():
    # zero é par; limite inferior de y não negativo
    assert choose_num(0, 0) == 0


def test_r1_c2_y_par_grande():
    assert choose_num(1, 1000) == 1000


def test_r1_c2_limite_y_impar_nao_entra_em_c2():
    # y = 5 é ímpar: limite do lado "não par"
    assert choose_num(1, 5) == 4


def test_r1_c2_limite_y_par_imediatamente_acima_de_impar():
    # y = 6 par, y = 5 ímpar: fronteira par/ímpar
    assert choose_num(1, 6) == 6


# ---------- C3: x == y com y ímpar ----------

def test_r1_c3_x_igual_y_impar_retorna_menos_1():
    assert choose_num(3, 3) == -1


def test_r1_c3_x_igual_y_impar_um():
    assert choose_num(1, 1) == -1


def test_r1_c3_limite_x_igual_y_par_nao_entra_em_c3():
    # x == y par deve cair em C2 e retornar y
    assert choose_num(2, 2) == 2


# ---------- C4: caso geral, y ímpar com x < y ----------

def test_r1_c4_y_impar_retorna_y_menos_1():
    assert choose_num(12, 15) == 14


def test_r1_c4_y_impar_x_uma_unidade_menor():
    # intervalo [4, 5]: maior par é 4
    assert choose_num(4, 5) == 4


def test_r1_c4_y_impar_intervalo_sem_par_retorna_menos_1():
    # intervalo [5, 5] já coberto por C3; aqui [6, 7] cobre par 6 (x par)
    assert choose_num(6, 7) == 6


def test_r1_c4_y_impar_x_ímpar_maior_que_y_menos_2():
    # intervalo [3, 9]: maior par é 8
    assert choose_num(3, 9) == 8


def test_r1_c4_y_um_com_x_zero():
    # y = 1 ímpar, x = 0 < y: caso geral retorna y - 1 = 0
    assert choose_num(0, 1) == 0


# ---------- Entradas inválidas / de borda (comportamento atual) ----------

def test_r1_entrada_negativa_y_par_retorna_y():
    # Código atual não valida positividade; y = -2 é par
    assert choose_num(-5, -2) == -2


def test_r1_entrada_negativa_y_impar_retorna_y_menos_1():
    # y = -3 ímpar, x = -5 < y: caso geral
    assert choose_num(-5, -3) == -4


def test_r1_entrada_negativa_x_maior_que_y_retorna_menos_1():
    assert choose_num(-1, -4) == -1


@pytest.mark.parametrize("x, y", [(1.0, 4.0), (1.5, 4.0)])
def test_r1_entrada_float_y_par_retorna_y(x, y):
    # Código atual aceita floats; y % 2 == 0 com 4.0 é True
    assert choose_num(x, y) == 4.0


def test_r1_entrada_float_y_impar_retorna_y_menos_1():
    assert choose_num(1.0, 5.0) == 4.0
