import pytest

from alvo import triples_sum_to_zero


# R1 — Exemplos da docstring


def test_r1_exemplo_sem_trio_zerado():
    # [1, 3, 5, 0]: nenhum trio distinto soma zero
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_com_trio_zerado_com_negativo_e_repetido_em_valor():
    # [1, 3, -2, 1]: 1 + 3 + (-2) = 2... trio (1, -2, 1) usa posições distintas
    # e soma zero: 1 + (-2) + 1 = 0
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_exemplo_sem_trio_zerado_todos_positivos():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_com_trio_zerado_lista_maior():
    # [2, 4, -5, 3, 9, 7]: 2 + 3 + (-5) = 0
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_lista_com_um_elemento_retorna_false():
    assert triples_sum_to_zero([1]) is False


# R1 — Casos de fronteira e de borda


def test_r1_lista_vazia_retorna_false():
    # Sem três elementos distintos, não há trio que some zero
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    # Menos de três elementos: impossível formar trio distinto
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_trio_de_exatamente_tres_elementos_que_somam_zero():
    assert triples_sum_to_zero([1, -1, 0]) is True


def test_r1_trio_de_exatamente_tres_elementos_que_nao_somam_zero():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_r1_trio_composto_apenas_por_zeros_em_posicoes_distintas():
    # Três zeros em posições distintas somam zero
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_dois_zeros_nao_formam_trio():
    # Apenas dois zeros: não há três elementos distintos
    assert triples_sum_to_zero([0, 0, 5]) is False


def test_r1_soma_zero_exigindo_tres_elementos_distintos_nao_pares():
    # Par (3, -3) soma zero, mas trio exige três elementos
    assert triples_sum_to_zero([3, -3]) is False


def test_r1_todos_negativos_retorna_false():
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_r1_lista_com_muitos_positivos_e_um_trio_negativo_zerado():
    assert triples_sum_to_zero([10, 20, 30, -40, -10]) is True


def test_r1_valores_grandes_que_somam_zero():
    assert triples_sum_to_zero([10**9, -10**9, 0]) is True


def test_r1_valores_grandes_que_nao_somam_zero():
    assert triples_sum_to_zero([10**9, 10**9, 1]) is False


# R1 — Entradas inválidas: a especificação não define o comportamento,
# portanto não há asserções sobre erros ou tipos inválidos.
