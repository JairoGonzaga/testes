import pytest
from alvo import choose_num


# R1 — Retorna o maior inteiro par em [x, y] (inclusivo), ou -1 se não existir.

# Caminho 1: if x > y -> return -1
def test_r1_x_maior_que_y_retorna_menos_um():
    assert choose_num(13, 12) == -1


def test_r1_x_maior_que_y_com_diferenca_de_um_retorna_menos_um():
    assert choose_num(5, 4) == -1


def test_r1_x_maior_que_y_com_pares_retorna_menos_um():
    assert choose_num(20, 10) == -1


def test_r1_limite_x_igual_y_menos_um_nao_dispara_caminho_x_maior():
    # x == y não satisfaz x > y; deve cair nos caminhos seguintes
    assert choose_num(7, 7) == -1


# Caminho 2: if y % 2 == 0 -> return y
def test_r1_y_par_retorna_y_exemplo_da_docstring():
    assert choose_num(12, 15) == 14


def test_r1_y_par_no_limite_inferior_do_intervalo():
    assert choose_num(4, 4) == 4


def test_r1_y_par_com_x_menor_retorna_y():
    assert choose_num(1, 10) == 10


def test_r1_y_par_com_x_igual_a_y_menos_um_retorna_y():
    assert choose_num(9, 10) == 10


def test_r1_y_zero_par_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_y_zero_com_x_menor_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_y_par_grande():
    assert choose_num(1, 1000) == 1000


# Caminho 3: if x == y -> return -1 (y ímpar e x == y)
def test_r1_x_igual_y_impar_retorna_menos_um():
    assert choose_num(7, 7) == -1


def test_r1_x_igual_y_impar_um_retorna_menos_um():
    assert choose_num(1, 1) == -1


def test_r1_x_igual_y_impar_grande_retorna_menos_um():
    assert choose_num(999, 999) == -1


# Caminho 4: return y - 1 (y ímpar, x < y)
def test_r1_y_impar_x_menor_retorna_y_menos_um():
    assert choose_num(12, 13) == 12


def test_r1_y_impar_x_menor_com_intervalo_maior_retorna_y_menos_um():
    assert choose_num(1, 15) == 14


def test_r1_y_impar_no_limite_x_igual_y_menos_um_retorna_y_menos_um():
    # x = y - 1 e y ímpar: intervalo tem apenas y, que é ímpar -> y - 1 é o par anterior
    # Implementação atual devolve y - 1 (fixado como comportamento atual)
    assert choose_num(6, 7) == 6


def test_r1_y_um_com_x_zero_retorna_zero():
    assert choose_num(0, 1) == 0


def test_r1_y_impar_x_menor_com_x_par_retorna_y_menos_um():
    assert choose_num(2, 3) == 2


# Fronteira entre caminhos: y par vs ímpar com x == y
def test_r1_fronteira_x_igual_y_par_versus_impar_par():
    assert choose_num(8, 8) == 8


def test_r1_fronteira_x_igual_y_par_versus_impar_impar():
    assert choose_num(9, 9) == -1


# Fronteira de x > y com valores próximos
def test_r1_fronteira_x_maior_que_y_por_um_com_y_par():
    assert choose_num(11, 10) == -1


def test_r1_fronteira_x_maior_que_y_por_um_com_y_impar():
    assert choose_num(8, 7) == -1
