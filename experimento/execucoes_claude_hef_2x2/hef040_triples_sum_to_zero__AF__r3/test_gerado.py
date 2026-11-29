import pytest

from alvo import triples_sum_to_zero


# R1 — Exemplos da docstring


def test_r1_docstring_exemplo_zero_e_positivos_retorna_false():
    # Regra R1: [1, 3, 5, 0] não possui três elementos distintos somando zero.
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_com_negativo_e_repetido_retorna_true():
    # Regra R1: [1, 3, -2, 1] possui a tripla (1, -2, 1)... considerando posições distintas, 1 + (-2) + 1 = 0.
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_todos_positivos_retorna_false():
    # Regra R1: [1, 2, 3, 7] não possui três elementos que somem zero.
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_com_tripla_valida_retorna_true():
    # Regra R1: [2, 4, -5, 3, 9, 7] possui a tripla (2, 3, -5) somando zero.
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_lista_unitaria_retorna_false():
    # Regra R1: uma lista com um único elemento não possui três elementos.
    assert triples_sum_to_zero([1]) is False


# R1 — Casos derivados da definição (três elementos distintos somando zero)


def test_r1_tripla_simples_de_zeros_nao_conta_com_menos_de_tres_elementos():
    # Regra R1: com apenas dois elementos não existe tripla distinta.
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_tripla_de_zeros_com_tres_elementos_retorna_true():
    # Regra R1: três elementos distintos (posições) 0 + 0 + 0 = 0.
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_lista_vazia_retorna_false():
    # Regra R1: sem elementos não há três elementos somando zero.
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    # Regra R1: a fronteira inferior de três elementos não é atingida.
    assert triples_sum_to_zero([1, -1]) is False


def test_r1_tripla_valida_no_inicio_da_lista_retorna_true():
    # Regra R1: a tripla (1, 2, -3) está no início da lista.
    assert triples_sum_to_zero([1, 2, -3, 10]) is True


def test_r1_tripla_valida_no_fim_da_lista_retorna_true():
    # Regra R1: a tripla (4, -1, -3) está no fim da lista.
    assert triples_sum_to_zero([10, 20, 4, -1, -3]) is True


def test_r1_tripla_com_todos_negativos_nao_soma_zero_retorna_false():
    # Regra R1: somente negativos não podem somar zero.
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_r1_tripla_com_todos_negativos_e_positivos_retorna_true():
    # Regra R1: (-4, 1, 3) soma zero.
    assert triples_sum_to_zero([-4, 1, 3]) is True


def test_r1_soma_quase_zero_retorna_false():
    # Regra R1: triplas próximas de zero mas não exatamente zero não contam.
    assert triples_sum_to_zero([1, 2, -4]) is False


def test_r1_elementos_repetidos_sem_soma_zero_retornam_false():
    # Regra R1: 2 + 2 + 2 = 6, não zero.
    assert triples_sum_to_zero([2, 2, 2]) is False


def test_r1_nenhuma_tripla_com_muitos_elementos_retorna_false():
    # Regra R1: nenhuma combinação de três elementos distintos soma zero.
    assert triples_sum_to_zero([1, 2, 4, 8, 16]) is False


def test_r1_tripla_valida_com_muitos_elementos_retorna_true():
    # Regra R1: (-10, 3, 7) soma zero entre vários elementos.
    assert triples_sum_to_zero([5, 8, -10, 11, 3, 7, 22]) is True
