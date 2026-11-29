import pytest

from alvo import triples_sum_to_zero


# R1 — Exemplos da docstring


def test_r1_docstring_exemplo_sem_trio_zero():
    # Verifica R1: [1, 3, 5, 0] não possui três elementos distintos somando zero
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_com_trio_zero():
    # Verifica R1: [1, 3, -2, 1] possui trio (1, -2, 1)... usando índices distintos: 1 + (-2) + 1 = 0
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_positivos_sem_trio_zero():
    # Verifica R1: [1, 2, 3, 7] não possui trio somando zero
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_com_trio_zero_mais_elementos():
    # Verifica R1: [2, 4, -5, 3, 9, 7] possui trio (2, 3, -5) somando zero
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_lista_com_um_elemento_retorna_false():
    # Verifica R1: lista com um único elemento não possui três elementos
    assert triples_sum_to_zero([1]) is False


# R1 — Casos de fronteira e variações


def test_r1_lista_vazia_retorna_false():
    # Verifica R1: lista vazia não possui três elementos distintos
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    # Verifica R1: com apenas dois elementos não há trio possível
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_exatamente_tres_elementos_somando_zero():
    # Verifica R1: três elementos distintos (posições) que somam zero
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_r1_exatamente_tres_elementos_nao_somando_zero():
    # Verifica R1: três elementos que não somam zero
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_r1_trio_com_todos_zeros():
    # Verifica R1: três zeros em posições distintas somam zero
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_dois_zeros_nao_formam_trio():
    # Verifica R1: apenas dois zeros, mesmo com outros elementos, não bastam se não houver trio
    assert triples_sum_to_zero([0, 0, 1]) is False


def test_r1_lista_so_negativos_sem_trio_zero():
    # Verifica R1: somente negativos não somam zero
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_r1_lista_so_positivos_sem_trio_zero():
    # Verifica R1: somente positivos não somam zero
    assert triples_sum_to_zero([1, 2, 3, 4, 5]) is False


def test_r1_trio_no_final_da_lista():
    # Verifica R1: trio que soma zero presente apenas no final da lista
    assert triples_sum_to_zero([5, 7, 9, -1, -2, 3]) is True


def test_r1_negativos_e_positivos_com_trio_zero():
    # Verifica R1: combinação de negativos e positivos formando trio zero
    assert triples_sum_to_zero([-4, 1, 3, 10]) is True
