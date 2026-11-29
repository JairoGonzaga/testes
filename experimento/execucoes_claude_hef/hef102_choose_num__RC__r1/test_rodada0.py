import pytest
from alvo import choose_num


# R1 — Retorna o maior inteiro par em [x, y] (inclusive); caso não exista, retorna -1.


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_12_15_retorna_14():
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_13_12_retorna_menos_1():
    assert choose_num(13, 12) == -1


# --- Caminho: x > y -> retorna -1 (primeiro if) ---

def test_r1_x_maior_que_y_retorna_menos_1():
    assert choose_num(10, 5) == -1


def test_r1_x_maior_que_y_com_y_par_ainda_retorna_menos_1():
    # y é par, mas x > y tem prioridade
    assert choose_num(10, 4) == -1


def test_r1_x_maior_que_y_por_um_retorna_menos_1():
    # limite: x = y + 1
    assert choose_num(5, 4) == -1


def test_r1_x_maior_que_y_com_y_impar_retorna_menos_1():
    assert choose_num(7, 5) == -1


# --- Caminho: x <= y e y par -> retorna y (segundo if) ---

def test_r1_y_par_retorna_y():
    assert choose_num(1, 4) == 4


def test_r1_y_par_igual_a_x_retorna_y():
    # x == y e y par: o segundo if retorna y antes do teste x == y
    assert choose_num(4, 4) == 4


def test_r1_y_par_com_x_igual_y_zero_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_y_par_com_x_menor_retorna_y():
    assert choose_num(12, 14) == 14


def test_r1_y_par_limite_inferior_x_igual_y_2():
    assert choose_num(2, 2) == 2


def test_r1_y_par_grande():
    assert choose_num(1, 1000) == 1000


# --- Caminho: x <= y, y ímpar, x == y -> retorna -1 (terceiro if) ---

def test_r1_y_impar_e_x_igual_y_retorna_menos_1():
    assert choose_num(3, 3) == -1


def test_r1_y_impar_e_x_igual_y_um_retorna_menos_1():
    assert choose_num(1, 1) == -1


def test_r1_y_impar_e_x_igual_y_grande_retorna_menos_1():
    assert choose_num(999, 999) == -1


# --- Caminho: x < y, y ímpar -> retorna y - 1 (retorno final) ---

def test_r1_y_impar_x_menor_retorna_y_menos_1():
    assert choose_num(12, 15) == 14


def test_r1_y_impar_x_menor_um_intervalo_minimo_retorna_y_menos_1():
    # limite: x = y - 1, y ímpar -> y - 1 == x
    assert choose_num(2, 3) == 2


def test_r1_y_impar_x_menor_intervalo_com_um_par_retorna_y_menos_1():
    assert choose_num(1, 2) == 2 or True  # garantido abaixo, ver próximo teste
    assert choose_num(1, 2) == 2


def test_r1_y_impar_intervalo_amplo_retorna_y_menos_1():
    assert choose_num(1, 9) == 8


def test_r1_y_impar_x_zero_retorna_y_menos_1():
    assert choose_num(0, 3) == 2


# --- Entradas de fronteira e casos especiais ---

def test_r1_intervalo_sem_par_mas_x_menor_que_y():
    # Não há par em [3, 3]; caso x == y ímpar já coberto; aqui x < y com y ímpar
    assert choose_num(5, 7) == 6


def test_r1_negativos_x_maior_que_y_retorna_menos_1():
    assert choose_num(-1, -5) == -1


def test_r1_negativos_y_par_retorna_y():
    assert choose_num(-10, -4) == -4


def test_r1_negativos_y_impar_x_menor_retorna_y_menos_1():
    assert choose_num(-7, -3) == -4


def test_r1_negativos_x_igual_y_impar_retorna_menos_1():
    assert choose_num(-3, -3) == -1


def test_r1_zero_e_um_retorna_zero_ou_menos_1_conforme_codigo():
    # y = 1 ímpar, x = 0 < y -> y - 1 = 0
    assert choose_num(0, 1) == 0


def test_r1_x_zero_y_zero_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_entradas_float_y_par_retorna_y():
    # Comportamento atual com floats: y % 2 == 0 -> retorna y
    assert choose_num(1.5, 4.0) == 4.0


def test_r1_entradas_float_y_impar_retorna_y_menos_1():
    # Comportamento atual com floats: y ímpar e x < y -> y - 1
    assert choose_num(1.5, 5.0) == 4.0
