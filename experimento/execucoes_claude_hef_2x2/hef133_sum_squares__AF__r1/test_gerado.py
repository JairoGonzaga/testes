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
    # ceil: [2, 5, 0] -> 4 + 25 + 0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativos_arredondados_para_cima():
    # For lst = [-2.4,1,1] the output should be 6
    # ceil: [-2, 1, 1] -> 4 + 1 + 1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


def test_r1_arredondamento_ocorre_antes_do_quadrado():
    # Garante que o arredondamento é aplicado ao valor original e depois elevado ao quadrado.
    # 1.1 -> ceil 2 -> 4 (não 1.21 arredondado)
    assert sum_squares([1.1]) == 4


def test_r1_valor_inteiro_nao_e_alterado_pelo_arredondamento():
    # Inteiros já são seus próprios tetos: 3 -> 3 -> 9
    assert sum_squares([3]) == 9


def test_r1_decimal_pequeno_positivo_sobe_para_um():
    # 0.1 -> ceil 1 -> 1
    assert sum_squares([0.1]) == 1


def test_r1_decimal_negativo_pequeno_vai_para_zero():
    # -0.5 -> ceil 0 (teto de -0.5 é 0) -> 0
    assert sum_squares([-0.5]) == 0


def test_r1_negativo_inteiro_nao_muda():
    # -3 -> ceil -3 -> 9
    assert sum_squares([-3]) == 9


def test_r1_negativo_decimal_arredonda_em_direcao_ao_zero():
    # -2.9 -> ceil -2 -> 4
    assert sum_squares([-2.9]) == 4


# Valores-limite: lista vazia e lista unitária.


def test_r1_lista_vazia_retorna_zero():
    # Soma de conjunto vazio de quadrados é 0.
    assert sum_squares([]) == 0


def test_r1_lista_com_um_zero():
    assert sum_squares([0]) == 0


def test_r1_lista_com_apenas_zeros_decimais():
    # 0.0 -> ceil 0 -> 0
    assert sum_squares([0.0, 0.0]) == 0


def test_r1_elemento_unico_decimal():
    # 2.0001 -> ceil 3 -> 9
    assert sum_squares([2.0001]) == 9


def test_r1_resultado_e_soma_de_todos_os_elementos():
    # Verifica soma (não média nem máximo): [1, 2] -> 1 + 4 = 5
    assert sum_squares([1, 2]) == 5


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_squares([2, 1, 3]) == sum_squares([1, 2, 3]) == 14


def test_r1_valores_grandes_inteiros():
    # 100 -> 100 -> 10000 ; 200 -> 200 -> 40000
    assert sum_squares([100, 200]) == 50000


def test_r1_mistura_positivos_negativos_e_decimais():
    # [1.5, -1.5, 2.0] -> ceil [2, -1, 2] -> 4 + 1 + 4 = 9
    assert sum_squares([1.5, -1.5, 2.0]) == 9
