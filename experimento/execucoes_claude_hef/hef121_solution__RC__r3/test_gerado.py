import pytest
from alvo import solution


# ---------- R1: soma dos elementos ímpares em posições pares (índice 0, 2, 4, ...) ----------

def test_r1_exemplo_1_docstring():
    # [5, 8, 7, 1]: índice 0 -> 5 (ímpar) soma; índice 2 -> 7 (ímpar) soma => 12
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_2_docstring():
    # Todos ímpares em posições pares (0, 2, 4) => 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_3_docstring():
    # 30 é par (índice 0), 24 é par (índice 2) => 0
    assert solution([30, 13, 24, 321]) == 0


def test_r1_lista_com_um_elemento_impar():
    # Único elemento está na posição 0 (par) e é ímpar
    assert solution([7]) == 7


def test_r1_lista_com_um_elemento_par():
    # Único elemento par na posição 0 => 0
    assert solution([8]) == 0


def test_r1_ignora_impares_em_posicoes_impares():
    # Ímpares apenas nos índices 1 e 3 => nada somado
    assert solution([2, 5, 4, 7]) == 0


def test_r1_apenas_posicoes_pares_contam():
    # Índices pares: 0 -> 1 (ímpar, soma), 2 -> 3 (ímpar, soma), índices ímpares ignorados => 4
    assert solution([1, 2, 3, 4]) == 4


def test_r1_ambos_criterios_ao_mesmo_tempo():
    # Índice par e ímpar: 1 (idx 0) soma; 2 (idx 1, par) não; 3 (idx 2) soma; 4 (idx 3) não => 4
    assert solution([1, 2, 3, 4]) == 4


def test_r1_lista_so_com_pares():
    assert solution([2, 4, 6, 8, 10]) == 0


def test_r1_lista_so_com_impares_posicoes_pares_e_impares():
    # Índices pares: 0,2,4 => 1+5+9 = 15
    assert solution([1, 3, 5, 7, 9]) == 15


def test_r1_comprimento_par_ultimo_indice_impar_ignorado():
    # Comprimento 4: último índice (3) é ímpar e não entra
    assert solution([1, 1, 1, 1]) == 2


def test_r1_comprimento_impar_ultimo_indice_par_incluido():
    # Comprimento 5: último índice (4) é par e entra se ímpar
    assert solution([1, 1, 1, 1, 1]) == 3


def test_r1_ultimo_elemento_em_posicao_par_impar_soma():
    # Índice 2 (par) com valor ímpar 9 entra
    assert solution([2, 4, 9]) == 9


def test_r1_ultimo_elemento_em_posicao_par_par_nao_soma():
    # Índice 2 (par) com valor par 8 não entra
    assert solution([1, 4, 8]) == 1


def test_r1_negativos_impares_em_posicoes_pares():
    # -3 % 2 == 1 em Python, logo é considerado ímpar => soma -3 + -5 = -8
    assert solution([-3, 2, -5]) == -8


def test_r1_negativos_pares_em_posicoes_pares_nao_somam():
    assert solution([-2, 3, -4]) == 0


def test_r1_zero_nao_soma():
    # 0 é par
    assert solution([0, 1, 0, 1, 0]) == 0


def test_r1_valores_grandes():
    # 10**9 + 1 é ímpar, índice 0; 10**9 é par, índice 1 (ignorado)
    assert solution([10**9 + 1, 10**9]) == 10**9 + 1


def test_r1_soma_resultado_negativo_e_positivo_misturados():
    # Índices pares: 0 -> 5, 2 -> -7 => -2
    assert solution([5, 100, -7, 100]) == -2


def test_r1_retorno_tipo_inteiro():
    result = solution([1, 2, 3])
    assert isinstance(result, int)
    assert result == 4


def test_r1_lista_vazia_retorna_zero():
    # Entrada não-vazia é pré-condição; o código atual retorna 0 para lista vazia
    assert solution([]) == 0
