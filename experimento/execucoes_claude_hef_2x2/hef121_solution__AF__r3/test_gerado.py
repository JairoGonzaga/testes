import pytest
from alvo import solution


# R1 — Soma dos elementos ímpares que estão em posições pares (índices 0, 2, 4, ...)

def test_r1_exemplo_1_soma_12():
    # [5, 8, 7, 1]: índice 0 -> 5 (ímpar), índice 2 -> 7 (ímpar) => 12
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_2_todos_impares_em_posicoes_pares_soma_9():
    # [3, 3, 3, 3, 3]: índices pares 0, 2, 4 -> 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_3_nenhum_impar_em_posicao_par_retorna_0():
    # [30, 13, 24, 321]: índice 0 -> 30 (par), índice 2 -> 24 (par) => 0
    assert solution([30, 13, 24, 321]) == 0


def test_r1_elemento_unico_impar_retorna_o_proprio_valor():
    # Lista não vazia com um único elemento (posição 0, par)
    assert solution([7]) == 7


def test_r1_elemento_unico_par_retorna_0():
    assert solution([8]) == 0


def test_r1_ignora_impares_em_posicoes_impares():
    # Ímpares apenas em posições ímpares (índices 1 e 3) não devem ser somados
    assert solution([2, 9, 4, 11]) == 0


def test_r1_soma_apenas_impares_nas_posicoes_pares_misturado():
    # índice 0 -> 1 (ímpar, soma), índice 1 -> 2 (ignora),
    # índice 2 -> 3 (ímpar, soma), índice 3 -> 4 (ignora), índice 4 -> 6 (ignora)
    assert solution([1, 2, 3, 4, 6]) == 4


def test_r1_negativos_impares_em_posicoes_pares():
    # -3 é ímpar em posição par (índice 0); -5 em índice 2 também
    assert solution([-3, 10, -5, 10]) == -8


def test_r1_zero_em_posicao_par_nao_contribui():
    # 0 é par; não deve alterar a soma
    assert solution([0, 5, 0, 7]) == 0


def test_r1_lista_com_todos_elementos_pares_retorna_0():
    assert solution([2, 4, 6, 8, 10]) == 0


def test_r1_posicoes_pares_com_valores_grandes():
    # índices 0 e 2 são ímpares: 1001 + 999 = 2000
    assert solution([1001, 0, 999, 0]) == 2000


def test_r1_lista_de_tamanho_par_considera_ultimo_indice_par():
    # Tamanho 4: índices pares 0 e 2 apenas; índice 3 é ímpar mas posição ímpar
    assert solution([1, 1, 1, 1]) == 2


def test_r1_lista_vazia_fora_do_escopo():
    # As regras definem apenas listas não vazias; não há comportamento especificado para []
    pytest.skip("Entrada vazia está fora do escopo das regras (lista não vazia).")
