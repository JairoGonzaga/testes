import math

import pytest

from alvo import sum_squares


# R1 — Soma dos quadrados após arredondar cada elemento para cima (ceil).

# --- Exemplos da especificação (R1) ---

def test_r1_exemplo_inteiros_1_2_3():
    # 1^2 + 2^2 + 3^2 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_1_4_9():
    # 1 + 16 + 81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_1_3_5_7():
    # 1 + 9 + 25 + 49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_floats_positivos_com_zero():
    # ceil -> [2, 5, 0] -> 4 + 25 + 0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_arredondado_para_cima():
    # ceil(-2.4) = -2 -> 4; ceil(1)=1 -> 1; ceil(1)=1 -> 1; total 6
    assert sum_squares([-2.4, 1, 1]) == 6


# --- Caminhos e casos de borda do laço (R1) ---

def test_r1_lista_vazia_retorna_zero():
    # Laço não executa: retorno é o valor inicial 0
    assert sum_squares([]) == 0


def test_r1_um_unico_elemento_inteiro():
    assert sum_squares([5]) == 25


def test_r1_um_unico_elemento_float_arredonda_para_cima():
    # ceil(2.1) = 3 -> 9
    assert sum_squares([2.1]) == 9


# --- Valores-limite do arredondamento (ceil) ---

def test_r1_limite_float_inteiro_exato_nao_muda():
    # ceil(3.0) = 3 -> 9
    assert sum_squares([3.0]) == 9


def test_r1_limite_logo_acima_de_inteiro_sobe():
    # ceil(3.000001) = 4 -> 16
    assert sum_squares([3.000001]) == 16


def test_r1_limite_logo_abaixo_de_inteiro_sobe():
    # ceil(2.999999) = 3 -> 9
    assert sum_squares([2.999999]) == 9


def test_r1_limite_zero_positivo_e_negativo():
    # ceil(0.0) = 0, ceil(-0.0) = 0 -> 0
    assert sum_squares([0.0, -0.0]) == 0


def test_r1_limite_negativo_pequeno_arredonda_para_zero():
    # ceil(-0.5) = 0 -> 0 ; ceil(-0.999) = 0 -> 0
    assert sum_squares([-0.5, -0.999]) == 0


def test_r1_limite_negativo_inteiro_exato():
    # ceil(-3.0) = -3 -> 9
    assert sum_squares([-3.0]) == 9


def test_r1_limite_negativo_logo_abaixo_de_inteiro():
    # ceil(-3.5) = -3 -> 9
    assert sum_squares([-3.5]) == 9


def test_r1_limite_negativo_logo_acima_de_inteiro():
    # ceil(-2.9) = -2 -> 4
    assert sum_squares([-2.9]) == 4


# --- Tipos numéricos e entradas inválidas ---

def test_r1_inteiros_negativos_sao_quadrados_positivos():
    # ceil(-4) = -4 -> 16 ; ceil(-1) = -1 -> 1 ; total 17
    assert sum_squares([-4, -1]) == 17


def test_r1_soma_com_repeticoes():
    assert sum_squares([2, 2, 2]) == 12


def test_r1_valores_grandes_inteiros():
    # 1000^2 + 2000^2 = 5_000_000
    assert sum_squares([1000, 2000]) == 5_000_000


def test_r1_bool_tratado_como_inteiro():
    # math.ceil(True) = 1 -> 1 ; math.ceil(False) = 0 -> 0 ; total 1
    assert sum_squares([True, False]) == 1


def test_r1_tupla_aceita_como_iteravel():
    # O código apenas itera sobre a entrada
    assert sum_squares((1, 2, 3)) == 14


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_squares(5)


def test_r1_elemento_nao_numerico_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_squares(["a"])


def test_r1_none_como_elemento_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_squares([None])


def test_r1_none_como_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_nan_levanta_valueerror():
    # math.ceil(float('nan')) levanta ValueError
    with pytest.raises(ValueError):
        sum_squares([float("nan")])


def test_r1_infinito_levanta_overflowerror():
    # math.ceil(float('inf')) levanta OverflowError
    with pytest.raises(OverflowError):
        sum_squares([float("inf")])
