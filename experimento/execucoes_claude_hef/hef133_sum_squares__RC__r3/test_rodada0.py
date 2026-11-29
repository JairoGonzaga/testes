import math

import pytest

from alvo import sum_squares


# R1 — Soma dos quadrados após arredondar cada elemento para cima (ceiling).

# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_inteiros_1_2_3():
    # 1^2 + 2^2 + 3^2 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_1_4_9():
    # 1 + 16 + 81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_1_3_5_7():
    # 1 + 9 + 25 + 49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_decimais_positivos_e_zero():
    # ceil -> [2, 5, 0] -> 4 + 25 + 0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_fracionario():
    # ceil -> [-2, 1, 1] -> 4 + 1 + 1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


# --- Caminhos e limites do laço (R1) ---

def test_r1_lista_vazia_retorna_zero():
    # Laço não executa; retorno inicial é 0
    assert sum_squares([]) == 0


def test_r1_elemento_unico_inteiro():
    assert sum_squares([5]) == 25


def test_r1_elemento_unico_fracionario_arredonda_para_cima():
    # ceil(0.5) = 1 -> 1
    assert sum_squares([0.5]) == 1


def test_r1_zero_isolado():
    assert sum_squares([0]) == 0


def test_r1_apenas_zeros():
    assert sum_squares([0, 0, 0]) == 0


# --- Limites do arredondamento para cima (R1) ---

def test_r1_inteiro_exato_nao_e_alterado():
    # ceil(3) = 3 -> 9
    assert sum_squares([3]) == 9


def test_r1_logo_acima_de_inteiro_sobe_um():
    # ceil(3.000001) = 4 -> 16
    assert sum_squares([3.000001]) == 16


def test_r1_logo_abaixo_de_inteiro_sobe_para_ele():
    # ceil(2.999999) = 3 -> 9
    assert sum_squares([2.999999]) == 9


def test_r1_fracao_pequena_positiva_sobe_para_um():
    # ceil(0.0001) = 1 -> 1
    assert sum_squares([0.0001]) == 1


def test_r1_fracao_pequena_negativa_vai_para_zero():
    # ceil(-0.0001) = 0 -> 0
    assert sum_squares([-0.0001]) == 0


def test_r1_negativo_inteiro_exato():
    # ceil(-2) = -2 -> 4
    assert sum_squares([-2]) == 4


def test_r1_negativo_fracionario_aproximando_de_zero():
    # ceil(-1.5) = -1 -> 1
    assert sum_squares([-1.5]) == 1




# --- Tipos numéricos aceitos (R1) ---

def test_r1_float_inteiro_equivalente():
    # ceil(2.0) = 2 -> 4
    assert sum_squares([2.0]) == 4


def test_r1_resultado_e_inteiro_com_entrada_inteira():
    result = sum_squares([1, 2, 3])
    assert result == 14
    assert isinstance(result, int)


def test_r1_resultado_com_entrada_fracionaria_e_inteiro():
    # math.ceil retorna int; ** 2 de int retorna int
    result = sum_squares([1.4, 4.2, 0])
    assert result == 29
    assert isinstance(result, int)


def test_r1_lista_grande_de_elementos():
    lst = list(range(1, 101))  # 1..100
    expected = sum(i * i for i in range(1, 101))  # 338350
    assert sum_squares(lst) == expected


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_squares([1.4, 4.2, 0]) == sum_squares([0, 4.2, 1.4])


def test_r1_elementos_repetidos_sao_somados():
    # ceil -> [2, 2, 2] -> 12
    assert sum_squares([1.1, 1.1, 1.1]) == 12


# --- Entradas inválidas (comportamento atual: propagação de exceção) ---

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, "2", 3])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, None])


def test_r1_nan_levanta_value_error():
    # math.ceil(float('nan')) lança ValueError
    with pytest.raises(ValueError):
        sum_squares([float("nan")])


def test_r1_infinito_levanta_overflow_error():
    # math.ceil(float('inf')) lança OverflowError
    with pytest.raises(OverflowError):
        sum_squares([float("inf")])


def test_r1_entrada_escalar_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(5)
