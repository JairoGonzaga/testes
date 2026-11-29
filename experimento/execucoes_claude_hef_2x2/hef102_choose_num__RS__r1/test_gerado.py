import pytest

from alvo import choose_num


# R1 — Retorna o maior inteiro par em [x, y] (inclusive); se não houver, retorna -1.


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_12_15_retorna_14():
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_13_12_retorna_menos_um():
    assert choose_num(13, 12) == -1


# --- Ramo: x > y -> -1 ---

def test_r1_x_maior_que_y_retorna_menos_um():
    assert choose_num(10, 5) == -1


def test_r1_x_maior_que_y_com_y_par_ainda_retorna_menos_um():
    # y é par, mas x > y tem prioridade e o resultado é -1
    assert choose_num(6, 4) == -1


def test_r1_x_maior_que_y_em_uma_unidade_retorna_menos_um():
    # Limite: x == y + 1
    assert choose_num(5, 4) == -1


def test_r1_x_igual_a_y_menos_um_ramo_x_maior_nao_aplica():
    # Limite: x == y - 1 (x < y), não deve cair no ramo x > y
    assert choose_num(3, 4) == 4


# --- Ramo: y par -> retorna y ---

def test_r1_y_par_retorna_y():
    assert choose_num(1, 10) == 10


def test_r1_y_par_igual_a_x_retorna_y():
    # x == y e y par: o ramo de y par vem antes do ramo x == y
    assert choose_num(4, 4) == 4


def test_r1_y_par_pequeno_zero_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_y_par_com_x_negativo_retorna_y():
    assert choose_num(-3, 2) == 2


def test_r1_y_par_grande():
    assert choose_num(1, 1000000) == 1000000


# --- Ramo: y ímpar e x == y -> -1 ---

def test_r1_y_impar_igual_a_x_retorna_menos_um():
    assert choose_num(7, 7) == -1


def test_r1_y_impar_igual_a_x_um_retorna_menos_um():
    assert choose_num(1, 1) == -1


def test_r1_y_impar_igual_a_x_negativo_retorna_menos_um():
    assert choose_num(-3, -3) == -1


# --- Ramo: y ímpar e x < y -> y - 1 ---

def test_r1_y_impar_maior_que_x_retorna_y_menos_um():
    assert choose_num(12, 15) == 14


def test_r1_y_impar_com_x_menos_um_de_y_retorna_y_menos_um():
    # Limite: x == y - 1 com y ímpar; y-1 ainda está no intervalo
    assert choose_num(14, 15) == 14


def test_r1_y_impar_com_x_menos_dois_de_y_retorna_y_menos_um():
    assert choose_num(13, 15) == 14


def test_r1_y_impar_com_x_negativo_retorna_y_menos_um():
    assert choose_num(-5, 3) == 2


def test_r1_y_impar_com_y_um_e_x_zero_retorna_zero():
    assert choose_num(0, 1) == 0


def test_r1_y_impar_com_y_menos_um_e_x_menos_um_negativo():
    assert choose_num(-2, -1) == -2


# --- Limites entre ramos e casos extremos ---

def test_r1_y_menos_um_nao_par_quando_y_par_nao_aplica():
    # y par com x < y: retorna y, não y-1
    assert choose_num(14, 16) == 16


def test_r1_intervalo_so_com_impares_retorna_menos_um():
    # Intervalo [3, 3] contém apenas o ímpar 3
    assert choose_num(3, 3) == -1


def test_r1_intervalo_com_par_no_meio_mas_y_impar():
    # Intervalo [2, 5]: maior par é 4 = y - 1
    assert choose_num(2, 5) == 4


def test_r1_mesmo_x_e_y_par_maior_que_zero():
    assert choose_num(8, 8) == 8


def test_r1_valores_grandes_negativos_y_par():
    assert choose_num(-100, -10) == -10


def test_r1_valores_grandes_negativos_y_impar():
    assert choose_num(-100, -11) == -1


def test_r1_x_maior_que_y_negativos():
    assert choose_num(-1, -2) == -1
