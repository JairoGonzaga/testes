import pytest

from alvo import pairs_sum_to_zero


# R1 — Retorna True se existirem dois elementos distintos (posições diferentes)
# na lista cuja soma é zero; caso contrário, retorna False.


# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_docstring_sem_par_com_zero():
    # Lista com 0 mas sem par de elementos distintos somando zero
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_docstring_sem_par_com_repeticao_de_1():
    # 1 + (-2) = -1, nenhum par soma zero
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_exemplo_docstring_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_docstring_existe_par_que_soma_zero():
    # 2 + (-2)? não; -5 + 5 = 0 -> True
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_exemplo_docstring_lista_unitaria():
    # Um único elemento não forma par de elementos distintos
    assert pairs_sum_to_zero([1]) is False


# --- Casos adicionais derivados da regra R1 ---

def test_r1_par_simples_positivo_negativo_retorna_true():
    assert pairs_sum_to_zero([3, -3]) is True


def test_r1_par_no_inicio_da_lista():
    assert pairs_sum_to_zero([-4, 4, 10]) is True


def test_r1_par_no_fim_da_lista():
    assert pairs_sum_to_zero([10, 20, -7, 7]) is True


def test_r1_par_com_valores_grandes():
    assert pairs_sum_to_zero([1000000, -1000000]) is True


def test_r1_elementos_iguais_nao_formam_par_valido_quando_sao_distintos_e_nao_somam_zero():
    # Dois elementos iguais não-zero não somam zero
    assert pairs_sum_to_zero([5, 5]) is False


def test_r1_zero_isolado_nao_forma_par():
    # Um único 0 não é um par de elementos distintos
    assert pairs_sum_to_zero([0]) is False


def test_r1_dois_zeros_formam_par_que_soma_zero():
    # Dois elementos distintos (posições diferentes) de valor 0 somam zero
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_com_outro_elemento_nao_nulo_nao_forma_par():
    assert pairs_sum_to_zero([0, 7]) is False


def test_r1_lista_vazia_retorna_false():
    # Sem elementos não há par de elementos distintos
    assert pairs_sum_to_zero([]) is False


def test_r1_multiplos_pares_possiveis_retorna_true():
    assert pairs_sum_to_zero([1, -1, 2, -2]) is True


def test_r1_par_somente_com_negativos_nao_soma_zero():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_soma_zero_exige_elementos_distintos_nao_o_mesmo_valor_duas_vezes():
    # Apenas um 3 na lista: 3 + 3 = 6 não é zero, e não há outro elemento para somar com ele
    assert pairs_sum_to_zero([3]) is False
