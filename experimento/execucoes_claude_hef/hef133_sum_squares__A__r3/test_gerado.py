import pytest
from alvo import sum_squares


# R1 — Cada elemento é arredondado para cima (ceiling) antes de ser elevado ao quadrado,
#      e o resultado é a soma desses quadrados.


def test_r1_exemplo_inteiros_positivos_1_2_3():
    # Exemplo da docstring: [1,2,3] -> 1 + 4 + 9 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_positivos_1_4_9():
    # Exemplo da docstring: [1,4,9] -> 1 + 16 + 81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_impares_1_3_5_7():
    # Exemplo da docstring: [1,3,5,7] -> 1 + 9 + 25 + 49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_decimais_positivos_e_zero():
    # Exemplo da docstring: [1.4,4.2,0] -> ceil: [2,5,0] -> 4 + 25 + 0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_fracionario_com_arredondamento_para_cima():
    # Exemplo da docstring: [-2.4,1,1] -> ceil: [-2,1,1] -> 4 + 1 + 1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


def test_r1_arredondamento_para_cima_de_valor_fracionario_pequeno():
    # 0.1 -> ceil = 1 -> 1^2 = 1
    assert sum_squares([0.1]) == 1


def test_r1_arredondamento_nao_altera_inteiro_exato():
    # 3.0 é inteiro: ceil(3.0) = 3 -> 9
    assert sum_squares([3.0]) == 9


def test_r1_negativo_fracionario_arredonda_em_direcao_a_zero():
    # ceil(-0.5) = 0 -> 0^2 = 0 (teste de fronteira do arredondamento para cima)
    assert sum_squares([-0.5]) == 0


def test_r1_negativo_inteiro_eleva_quadrado_positivo():
    # -3 -> ceil = -3 -> 9
    assert sum_squares([-3]) == 9


def test_r1_lista_vazia_retorna_zero():
    # Fronteira: soma de conjunto vazio é 0
    assert sum_squares([]) == 0


def test_r1_lista_com_um_unico_zero():
    # Fronteira: zero elevado ao quadrado é 0
    assert sum_squares([0]) == 0


def test_r1_elemento_unico_positivo_fracionario():
    # 2.000001 -> ceil = 3 -> 9
    assert sum_squares([2.000001]) == 9


def test_r1_soma_e_independente_da_ordem_dos_elementos():
    # Mesma soma de quadrados para permutações da mesma lista
    assert sum_squares([4.2, 1.4, 0]) == sum_squares([0, 1.4, 4.2])


def test_r1_multiplos_negativos_e_positivos_fracionarios():
    # [-1.1, 2.9, -0.2] -> ceil: [-1, 3, 0] -> 1 + 9 + 0 = 10
    assert sum_squares([-1.1, 2.9, -0.2]) == 10
