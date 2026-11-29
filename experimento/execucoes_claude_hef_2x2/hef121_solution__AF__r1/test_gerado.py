import pytest
from alvo import solution


# R1 — Soma dos elementos ímpares que estão em posições pares (índices 0, 2, 4, ...)

def test_r1_exemplo_1_soma_impares_em_posicoes_pares():
    # índices pares: 0 -> 5 (ímpar, soma), 2 -> 7 (ímpar, soma); 8 e 1 ignorados
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_2_todos_impares_em_posicoes_pares():
    # índices 0, 2, 4 -> 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_3_nenhum_impar_em_posicao_par():
    # índices pares: 30 e 24 (pares); 321 está em índice ímpar
    assert solution([30, 13, 24, 321]) == 0


def test_r1_lista_unitaria_impar():
    # único elemento está na posição 0 (par) e é ímpar
    assert solution([7]) == 7


def test_r1_lista_unitaria_par():
    # único elemento está na posição 0 (par), mas não é ímpar
    assert solution([4]) == 0


def test_r1_ignora_impares_em_posicoes_impares():
    # somente o 1 (índice 0) conta; o 9 (índice 1) e o 11 (índice 3) são ignorados
    assert solution([1, 9, 2, 11]) == 1


def test_r1_ignora_pares_em_posicoes_pares():
    # índices pares 0, 2, 4 têm valores pares -> resultado 0
    assert solution([2, 1, 4, 3, 6]) == 0


def test_r1_inclui_ultima_posicao_par_quando_lista_tem_tamanho_impar():
    # índice 4 (último, par) contém 9 ímpar -> deve somar
    assert solution([0, 0, 0, 0, 9]) == 9


def test_r1_ultima_posicao_impar_nao_entra_na_soma():
    # tamanho par: último índice (3) é ímpar -> não entra
    assert solution([2, 2, 2, 5]) == 0


def test_r1_numeros_negativos_impares_em_posicoes_pares():
    # -3 (índice 0) e -5 (índice 2) são ímpares -> soma -8
    assert solution([-3, 10, -5, 4]) == -8


def test_r1_zero_em_posicao_par_nao_e_impar():
    # zero é par; não deve contribuir
    assert solution([0, 1, 0, 1]) == 0


def test_r1_mistura_negativos_e_positivos():
    # 5 (índice 0) + (-7) (índice 2) = -2
    assert solution([5, 4, -7, 3]) == -2
