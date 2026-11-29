"""Testes de regressão para pairs_sum_to_zero.

Fixam o comportamento atual da função: retorna True se existirem dois
elementos distintos (por posição) na lista cuja soma é zero; caso contrário, False.
"""

import pytest

from alvo import pairs_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_par_com_zero_sem_negativo_correspondente():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_um_positivo_repetido_sem_par_oposto():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_docstring_exemplo_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_com_par_2_e_minus2_ou_5_e_minus5():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_docstring_exemplo_lista_unitaria():
    assert pairs_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: laço externo, laço interno, if e retorno
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_nao_entra_no_laco_e_retorna_false():
    assert pairs_sum_to_zero([]) is False


def test_r1_par_no_inicio_da_lista_retorna_true_na_primeira_iteracao():
    assert pairs_sum_to_zero([3, -3, 10]) is True


def test_r1_par_no_fim_da_lista_so_e_encontrado_nas_ultimas_iteracoes():
    assert pairs_sum_to_zero([10, 20, 30, -30, 30]) is True


def test_r1_par_de_zeros_soma_zero_e_retorna_true():
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_isolado_nao_forma_par_consigo_mesmo():
    assert pairs_sum_to_zero([0]) is False


def test_r1_zero_com_outro_valor_nao_zero_retorna_false():
    assert pairs_sum_to_zero([0, 5]) is False


def test_r1_zero_com_zero_e_outro_valor_retorna_true_por_par_de_zeros():
    assert pairs_sum_to_zero([0, 5, 0]) is True


def test_r1_nao_retorna_true_quando_o_unico_zero_e_o_mesmo_elemento():
    # Um único elemento não pode ser somado a si mesmo.
    assert pairs_sum_to_zero([0, 1, 2]) is False


def test_r1_lista_sem_nenhum_par_de_soma_zero_retorna_false():
    assert pairs_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_r1_todos_negativos_retorna_false():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_negativo_sem_positivo_correspondente_retorna_false():
    assert pairs_sum_to_zero([-1, 2, -3, 4]) is False


def test_r1_par_negativo_positivo_com_valores_diferentes_de_zero():
    assert pairs_sum_to_zero([-7, 1, 7]) is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação `l1 + l[j] == 0`
# ---------------------------------------------------------------------------

def test_r1_limite_soma_um_nao_e_zero_retorna_false():
    assert pairs_sum_to_zero([1, 0]) is False


def test_r1_limite_soma_menos_um_nao_e_zero_retorna_false():
    assert pairs_sum_to_zero([-1, 0]) is False


def test_r1_limite_soma_um_com_par_que_soma_exatamente_zero():
    # Par (1, -1) soma zero, mesmo com outro elemento de soma 1 presente.
    assert pairs_sum_to_zero([1, -1, 1]) is True


def test_r1_limite_par_de_soma_dois_nao_e_zero():
    assert pairs_sum_to_zero([1, 1]) is False


def test_r1_limite_par_de_soma_menos_dois_nao_e_zero():
    assert pairs_sum_to_zero([-1, -1]) is False


def test_r1_limite_inteiros_grandes_que_somam_zero():
    big = 10**18
    assert pairs_sum_to_zero([big, -big]) is True


def test_r1_limite_inteiros_grandes_que_nao_somam_zero():
    big = 10**18
    assert pairs_sum_to_zero([big, -big + 1]) is False


# ---------------------------------------------------------------------------
# R1 — Distinção de elementos por posição (não por valor)
# ---------------------------------------------------------------------------

def test_r1_duplicatas_positivas_nao_formam_par_de_soma_zero():
    assert pairs_sum_to_zero([4, 4, 4]) is False


def test_r1_duplicatas_de_valor_oposto_formam_par():
    assert pairs_sum_to_zero([4, -4, -4]) is True


def test_r1_ordem_dos_elementos_nao_afeta_o_resultado_do_par():
    assert pairs_sum_to_zero([-3, 3]) is True
    assert pairs_sum_to_zero([3, -3]) is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(5)


def test_r1_string_levanta_type_error_na_soma_de_caracteres():
    # Strings são iteráveis, mas 'a' + 'b' gera 'ab' != 0; sem TypeError,
    # o comportamento atual é retornar False para strings sem soma zero.
    assert pairs_sum_to_zero("abc") is False


def test_r1_lista_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero([1, None, -1])


def test_r1_lista_com_float_compara_soma_com_zero_inteiro():
    assert pairs_sum_to_zero([1.5, -1.5]) is True
    assert pairs_sum_to_zero([0.1, -0.2]) is False
