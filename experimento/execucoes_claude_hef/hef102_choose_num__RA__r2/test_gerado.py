import pytest

from alvo import choose_num


# R1 — Retorna o maior inteiro par em [x, y] (inclusive); se não existir, retorna -1.


# --- Caminho 1: x > y -> -1 ---

def test_r1_x_maior_que_y_retorna_menos_um():
    # Exemplo da docstring: choose_num(13, 12) = -1
    assert choose_num(13, 12) == -1


def test_r1_x_maior_que_y_por_um_retorna_menos_um():
    # Limite logo acima da condição x > y
    assert choose_num(5, 4) == -1


def test_r1_x_maior_que_y_com_ambos_pares_retorna_menos_um():
    # x > y mesmo com ambos pares: a primeira guarda vence
    assert choose_num(14, 12) == -1


def test_r1_x_maior_que_y_com_grande_diferenca_retorna_menos_um():
    assert choose_num(100, 1) == -1


# --- Caminho 2: x <= y e y par -> y ---

def test_r1_y_par_retorna_y_exemplo_docstring():
    # Exemplo da docstring não cobre este ramo; y=14 é par e está em [12, 14]
    assert choose_num(12, 14) == 14


def test_r1_y_par_com_x_igual_a_y_retorna_y():
    # Limite x == y com y par
    assert choose_num(2, 2) == 2


def test_r1_y_par_com_intervalo_amplo_retorna_y():
    assert choose_num(1, 100) == 100


def test_r1_y_par_zero_retorna_zero():
    # Limite inferior de inteiro par
    assert choose_num(0, 0) == 0


def test_r1_y_par_com_x_zero_retorna_y():
    assert choose_num(0, 2) == 2


# --- Caminho 3: x <= y, y ímpar e x == y -> -1 ---

def test_r1_y_impar_igual_x_retorna_menos_um():
    # Sem inteiro par em [7, 7]
    assert choose_num(7, 7) == -1


def test_r1_y_impar_igual_x_um_retorna_menos_um():
    # Limite inferior de inteiro positivo ímpar
    assert choose_num(1, 1) == -1


# --- Caminho 4: x < y, y ímpar -> y - 1 ---

def test_r1_y_impar_com_x_menor_retorna_y_menos_um():
    # Exemplo da docstring: choose_num(12, 15) = 14
    assert choose_num(12, 15) == 14


def test_r1_y_impar_com_x_uma_unidade_abaixo_retorna_y_menos_um():
    # Limite: x == y - 1 (intervalo de dois inteiros, y ímpar)
    assert choose_num(2, 3) == 2


def test_r1_y_impar_com_x_zero_retorna_y_menos_um():
    assert choose_num(0, 5) == 4


def test_r1_y_impar_com_intervalo_amplo_retorna_y_menos_um():
    assert choose_num(10, 99) == 98


# --- Limites das comparações dos dois lados ---

def test_r1_limite_x_igual_y_par_versus_impar():
    # Mesmo x == y: par retorna y, ímpar retorna -1
    assert choose_num(4, 4) == 4
    assert choose_num(5, 5) == -1


def test_r1_limite_x_menor_y_por_um_com_y_par():
    # x < y, y par: retorna y (não y - 1)
    assert choose_num(3, 4) == 4


def test_r1_limite_x_maior_y_por_um_com_y_par():
    # x > y, y par: a guarda x > y prevalece sobre a paridade
    assert choose_num(4, 3) == -1


# --- Entradas inválidas / atípicas (comportamento atual, sem tratamento explícito) ---

def test_r1_negativos_x_maior_que_y_retorna_menos_um():
    # Entradas negativas não são tratadas pela docstring; registra o comportamento atual
    assert choose_num(-1, -3) == -1


def test_r1_negativo_par_com_x_menor_retorna_y():
    # y negativo e par: -4 % 2 == 0 em Python -> retorna y
    assert choose_num(-6, -4) == -4


def test_r1_negativo_impar_com_x_menor_retorna_y_menos_um():
    # y negativo e ímpar: -3 % 2 == 1 -> y - 1
    assert choose_num(-5, -3) == -4


def test_r1_negativo_impar_igual_x_retorna_menos_um():
    assert choose_num(-3, -3) == -1


def test_r1_float_par_retorna_y_como_float():
    # Tipos não-inteiros: y=4.0 % 2 == 0 -> retorna y
    assert choose_num(2.0, 4.0) == 4.0


def test_r1_float_impar_com_x_menor_retorna_y_menos_um():
    # y=5.0 ímpar -> y - 1 = 4.0
    assert choose_num(2.0, 5.0) == 4.0


def test_r1_float_fracionario_y_retorna_y_menos_um():
    # y=4.5: 4.5 % 2 == 0.5 != 0 -> segue para x == y? não; retorna y - 1
    assert choose_num(1.0, 4.5) == 3.5


@pytest.mark.parametrize(
    "x, y, esperado",
    [
        (12, 15, 14),
        (13, 12, -1),
        (12, 14, 14),
        (7, 7, -1),
        (2, 2, 2),
        (2, 3, 2),
        (5, 4, -1),
    ],
)
def test_r1_tabela_de_casos_de_regressao(x, y, esperado):
    assert choose_num(x, y) == esperado
