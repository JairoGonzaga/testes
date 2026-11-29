import pytest
from alvo import pairs_sum_to_zero


# R1 — Retorna True se existirem dois elementos distintos (posições diferentes)
# na lista cuja soma seja zero; caso contrário, retorna False.


# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_docstring_sem_par_com_zero():
    # [1, 3, 5, 0]: 0 + 0 não é par distinto; nenhum par soma zero
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_docstring_sem_par_com_negativo_repetido_em_um_so():
    # [1, 3, -2, 1]: -2 + 2 não existe; 1 + (-1) não existe
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_exemplo_docstring_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_docstring_com_par_que_soma_zero():
    # (2, -2)... aqui o par é (-5, 5)
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_exemplo_docstring_lista_de_um_elemento():
    assert pairs_sum_to_zero([1]) is False


# --- Casos adicionais derivados de R1 ---

def test_r1_par_simples_positivo_negativo():
    assert pairs_sum_to_zero([3, -3]) is True


def test_r1_par_no_inicio_da_lista():
    assert pairs_sum_to_zero([-4, 1, 2, 4]) is True


def test_r1_par_no_fim_da_lista():
    assert pairs_sum_to_zero([9, 8, 7, -7]) is True


def test_r1_par_separado_por_varios_elementos():
    assert pairs_sum_to_zero([10, 20, 30, 40, -40]) is True


def test_r1_ordem_invertida_do_par_tambem_vale():
    assert pairs_sum_to_zero([-6, 6]) is True
    assert pairs_sum_to_zero([6, -6]) is True


def test_r1_elementos_distintos_exigidos_zero_isolado_nao_basta():
    # Um único zero não forma par com dois elementos distintos
    assert pairs_sum_to_zero([0]) is False


def test_r1_dois_zeros_sao_elementos_distintos_e_somam_zero():
    # Dois elementos distintos (posições diferentes) de valor 0 somam zero
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_com_outro_valor_nao_soma_zero():
    assert pairs_sum_to_zero([0, 5]) is False


def test_r1_lista_vazia_nao_tem_par():
    assert pairs_sum_to_zero([]) is False


def test_r1_mesmo_valor_nao_negativo_repetido_nao_soma_zero():
    # 5 + 5 = 10, não zero
    assert pairs_sum_to_zero([5, 5]) is False


def test_r1_par_negativo_negativo_nao_soma_zero():
    assert pairs_sum_to_zero([-3, -3]) is False


def test_r1_varios_pares_possiveis_basta_um():
    assert pairs_sum_to_zero([1, -1, 2, -2, 3, -3]) is True


def test_r1_soma_proxima_de_zero_nao_e_zero():
    assert pairs_sum_to_zero([3, -4]) is False


def test_r1_grandes_inteiros():
    assert pairs_sum_to_zero([10**12, -10**12]) is True
    assert pairs_sum_to_zero([10**12, -10**12 + 1]) is False
