import math

import pytest

from alvo import sum_squares


# R1 — Soma dos quadrados após arredondar cada elemento para cima (ceiling).


def test_r1_exemplo_inteiros_1_2_3():
    # For lst = [1,2,3] the output should be 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_1_4_9():
    # For lst = [1,4,9] the output should be 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_1_3_5_7():
    # For lst = [1,3,5,7] the output should be 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_decimais_arredondados_para_cima():
    # For lst = [1.4,4.2,0] the output should be 29
    # ceil: 2, 5, 0 -> 4 + 25 + 0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_arredondado_para_cima():
    # For lst = [-2.4,1,1] the output should be 6
    # ceil: -2, 1, 1 -> 4 + 1 + 1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


def test_r1_arredondamento_ceiling_e_nao_round():
    # Ceiling de 1.1 é 2 (round seria 1): 4
    assert sum_squares([1.1]) == 4


def test_r1_arredondamento_para_cima_de_negativo_proximo_de_zero():
    # Ceiling de -0.5 é 0 (não -1): 0
    assert sum_squares([-0.5]) == 0


def test_r1_inteiro_exato_nao_muda():
    # Valor já inteiro permanece igual ao ser arredondado
    assert sum_squares([3, -3]) == 18


def test_r1_lista_vazia_retorna_zero():
    # Soma vazia de quadrados é zero (fronteira)
    assert sum_squares([]) == 0


def test_r1_elemento_unico_zero():
    assert sum_squares([0]) == 0


def test_r1_elemento_unico_negativo_inteiro():
    assert sum_squares([-5]) == 25


def test_r1_elemento_unico_decimal_positivo():
    # ceil(2.0001) = 3 -> 9
    assert sum_squares([2.0001]) == 9


def test_r1_resultado_e_soma_dos_quadrados_de_valores_ceiling():
    values = [0.2, -1.7, 3.9, -4.0]
    expected = sum(math.ceil(v) ** 2 for v in values)
    assert sum_squares(values) == expected
