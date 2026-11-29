import pytest
from alvo import solution


# R1 — Soma dos elementos ímpares que estão em posições pares (índices 0, 2, 4, ...)

def test_r1_exemplo_1_soma_12():
    # [5, 8, 7, 1]: posições pares são índices 0 (5) e 2 (7); ímpares entre eles: 5 e 7 -> 12
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_2_todos_impares_em_posicoes_pares():
    # [3, 3, 3, 3, 3]: índices 0, 2, 4 são ímpares -> 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_3_nenhum_impar_em_posicao_par():
    # [30, 13, 24, 321]: índices pares 0 (30) e 2 (24) são pares -> 0
    assert solution([30, 13, 24, 321]) == 0


def test_r1_lista_com_um_elemento_impar():
    # Lista de um único elemento ímpar, na posição 0 (par) -> o próprio valor
    assert solution([7]) == 7


def test_r1_lista_com_um_elemento_par():
    # Lista de um único elemento par na posição 0 -> 0
    assert solution([8]) == 0


def test_r1_elementos_impares_em_posicoes_impares_sao_ignorados():
    # Ímpares apenas nos índices 1 e 3 não devem contar -> 0
    assert solution([2, 5, 4, 9]) == 0


def test_r1_somente_posicoes_pares_contam_mesmo_com_impares_intercalados():
    # Índices pares: 0 (1), 2 (3), 4 (5) -> ímpares; índices ímpares ignorados -> 9
    assert solution([1, 2, 3, 4, 5]) == 9


def test_r1_negativos_impares_em_posicao_par():
    # Ímpares negativos em posições pares devem ser somados normalmente: -3 + -5 = -8
    assert solution([-3, 2, -5, 4]) == -8


def test_r1_mistura_de_negativos_e_positivos():
    # Índices pares: 0 (-1, ímpar), 2 (3, ímpar) -> -1 + 3 = 2
    assert solution([-1, 10, 3, 10]) == 2


def test_r1_zero_em_posicao_par_nao_contribui():
    # Zero é par; não contribui -> 0
    assert solution([0, 1, 0, 1]) == 0


def test_r1_lista_so_de_pares_retorna_zero():
    assert solution([2, 4, 6, 8, 10]) == 0


def test_r1_ultima_posicao_par_em_lista_de_tamanho_impar():
    # Tamanho 5: último índice par é 4. [2, 1, 2, 1, 9] -> 9
    assert solution([2, 1, 2, 1, 9]) == 9


def test_r1_ultima_posicao_em_lista_de_tamanho_par_nao_e_par():
    # Tamanho 4: último índice é 3 (ímpar). [2, 1, 2, 9] -> 0
    assert solution([2, 1, 2, 9]) == 0
