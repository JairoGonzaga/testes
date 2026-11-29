import pytest
from alvo import choose_num


# R1 — Retorna o maior inteiro par em [x, y] (inclusive); se não existir, retorna -1.


# --- Caminho 1: x > y -> -1 ---

def test_r1_x_maior_que_y_retorna_menos_um():
    # Exemplo da docstring
    assert choose_num(13, 12) == -1


def test_r1_x_maior_que_y_por_um_retorna_menos_um():
    # Limite: x == y + 1
    assert choose_num(5, 4) == -1


def test_r1_x_maior_que_y_com_y_par_retorna_menos_um():
    # x > y tem prioridade mesmo que y seja par
    assert choose_num(10, 8) == -1


def test_r1_x_maior_que_y_com_y_impar_retorna_menos_um():
    assert choose_num(10, 7) == -1


def test_r1_x_maior_que_y_com_valores_grandes_retorna_menos_um():
    assert choose_num(1000001, 1000000) == -1


# --- Caminho 2: x <= y e y par -> y ---

def test_r1_y_par_retorna_y_exemplo_docstring_intervalo_nao_trivial():
    # Exemplo da docstring com y ímpar; aqui y par no intervalo [12, 14]
    assert choose_num(12, 14) == 14


def test_r1_y_par_e_x_igual_y_retorna_y():
    # Limite: x == y, y par
    assert choose_num(4, 4) == 4


def test_r1_y_par_com_x_menor_retorna_y():
    assert choose_num(1, 10) == 10


def test_r1_y_zero_retorna_zero():
    # Zero é par; limite inferior de inteiros não negativos
    assert choose_num(0, 0) == 0


def test_r1_y_zero_com_x_zero_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_y_par_com_x_um_retorna_y():
    # Limite: x mínimo positivo
    assert choose_num(1, 2) == 2


def test_r1_y_par_grande_retorna_y():
    assert choose_num(1, 1000000) == 1000000


def test_r1_y_par_com_x_negativo_retorna_y():
    # Código não valida entradas; comportamento atual para negativos
    assert choose_num(-5, 4) == 4


# --- Caminho 3: x <= y, y ímpar e x == y -> -1 ---

def test_r1_y_impar_e_x_igual_y_retorna_menos_um():
    # Exemplo: nenhum inteiro par em [3, 3]
    assert choose_num(3, 3) == -1


def test_r1_y_um_e_x_um_retorna_menos_um():
    # Limite: menor ímpar positivo
    assert choose_num(1, 1) == -1


def test_r1_y_impar_negativo_e_x_igual_y_retorna_menos_um():
    assert choose_num(-3, -3) == -1


# --- Caminho 4: x < y, y ímpar -> y - 1 ---

def test_r1_y_impar_com_x_menor_retorna_y_menos_um():
    # Exemplo da docstring
    assert choose_num(12, 15) == 14


def test_r1_y_impar_com_intervalo_de_dois_retorna_y_menos_um():
    # Limite: x == y - 1 (y - 1 é par e está no intervalo)
    assert choose_num(2, 3) == 2


def test_r1_y_impar_com_x_igual_y_menos_um_retorna_y_menos_um():
    assert choose_num(4, 5) == 4


def test_r1_y_impar_com_x_zero_retorna_y_menos_um():
    assert choose_num(0, 9) == 8


def test_r1_y_um_com_x_zero_retorna_zero():
    # Limite: y ímpar mínimo com x < y; y - 1 = 0
    assert choose_num(0, 1) == 0


def test_r1_y_impar_grande_retorna_y_menos_um():
    assert choose_num(1, 999999) == 999998


def test_r1_y_impar_com_x_negativo_retorna_y_menos_um():
    assert choose_num(-10, 7) == 6


# --- Limites de paridade adjacentes ---

def test_r1_limite_par_logo_acima_de_x_impar():
    # x ímpar, y = x + 1 (par) -> retorna y
    assert choose_num(7, 8) == 8


def test_r1_limite_impar_logo_acima_de_x_par():
    # x par, y = x + 1 (ímpar) -> retorna y - 1 == x
    assert choose_num(8, 9) == 8


# --- Entradas não inteiras / inválidas: comportamento atual ---

def test_r1_x_float_y_par_retorna_y():
    # Código aceita floats; y par (inteiro) é retornado
    assert choose_num(1.5, 4) == 4


def test_r1_y_float_impar_retorna_y_menos_um_float():
    # y float ímpar: y % 2 == 1.0 != 0, x < y -> y - 1
    assert choose_num(1, 5.0) == 4.0


def test_r1_y_float_par_retorna_y_float():
    assert choose_num(1, 4.0) == 4.0


def test_r1_x_maior_com_floats_retorna_menos_um():
    assert choose_num(4.5, 4.2) == -1


def test_r1_y_nao_inteiro_fracionario_retorna_y_menos_um():
    # y = 5.5: 5.5 % 2 != 0, x < y -> 4.5
    assert choose_num(1, 5.5) == 4.5


def test_r1_y_nao_inteiro_com_x_igual_y_retorna_menos_um():
    # x == y, y não par -> -1
    assert choose_num(5.5, 5.5) == -1
