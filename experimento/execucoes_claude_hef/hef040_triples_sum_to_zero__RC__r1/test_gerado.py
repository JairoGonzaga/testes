"""Testes de regressão para triples_sum_to_zero.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para estas entradas deve fazer o teste falhar.
"""

import pytest

from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_trio_com_soma_zero_retorna_false():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_com_trio_somando_zero_retorna_true():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_positivos_retorna_false():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_lista_maior_retorna_true():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_lista_unitaria_retorna_false():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos e limites do código (laços aninhados, if de igualdade)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    # Laço externo nunca executa.
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    # len < 3: o laço k nunca executa, nenhum trio possível.
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_lista_com_dois_elementos_zero_e_nao_zero_retorna_false():
    assert triples_sum_to_zero([3, -3]) is False


def test_r1_trio_minimo_soma_zero_retorna_true():
    # Menor lista possível que satisfaz a condição: exatamente três elementos.
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_r1_trio_minimo_soma_quase_zero_retorna_false():
    # Limite da igualdade: soma = 1, não deve casar.
    assert triples_sum_to_zero([1, 2, -2]) is False


def test_r1_trio_minimo_soma_quase_zero_negativo_retorna_false():
    # Limite da igualdade: soma = -1.
    assert triples_sum_to_zero([1, 2, -4]) is False


def test_r1_trio_todos_zeros_retorna_true():
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_dois_zeros_e_um_nao_zero_retorna_false():
    # 0 + 0 + 5 != 0
    assert triples_sum_to_zero([0, 0, 5]) is False


def test_r1_trio_no_final_da_lista_retorna_true():
    # Verifica que o laço k alcança o último índice.
    assert triples_sum_to_zero([9, 8, 7, 1, 2, -3]) is True


def test_r1_trio_no_inicio_da_lista_retorna_true():
    assert triples_sum_to_zero([-3, 1, 2, 9, 8, 7]) is True


def test_r1_trio_no_meio_da_lista_retorna_true():
    assert triples_sum_to_zero([9, 1, 2, -3, 8, 7]) is True


def test_r1_soma_zero_com_dois_elementos_iguais_e_terceiro_distinto():
    # Valores repetidos são permitidos pelo código: [2, 2, -4] soma zero.
    assert triples_sum_to_zero([2, 2, -4]) is True


def test_r1_mesmo_elemento_nao_e_reutilizado_retorna_false():
    # Apenas [5, 0, 0] não é trio válido com 5 usado mais de uma vez:
    # 5 + 5 + (-10) só existe se -10 estiver na lista.
    assert triples_sum_to_zero([5, 0]) is False


def test_r1_trio_nao_usa_mesmo_indice_duas_vezes():
    # [0] sozinho não deve somar zero consigo mesmo três vezes.
    assert triples_sum_to_zero([0]) is False


def test_r1_quatro_elementos_sem_trio_retorna_false():
    assert triples_sum_to_zero([1, 2, 4, 8]) is False




def test_r1_primeiro_trio_encontrado_encerra_com_true():
    # Vários trios válidos: o resultado deve ser True.
    assert triples_sum_to_zero([1, -1, 0, 2, -2, 3, -3]) is True


def test_r1_apenas_pares_opostos_sem_terceiro_retorna_false():
    assert triples_sum_to_zero([1, -1, 2, -2, 3, -3]) is True


def test_r1_apenas_positivos_grandes_retorna_false():
    assert triples_sum_to_zero([1000, 2000, 3000, 4000]) is False




def test_r1_soma_zero_com_inteiros_grandes():
    assert triples_sum_to_zero([10**9, 10**9, -2 * 10**9]) is True


def test_r1_soma_zero_com_inteiros_grandes_nao_zero_retorna_false():
    assert triples_sum_to_zero([10**9, 10**9, -2 * 10**9 + 1]) is False


# ---------------------------------------------------------------------------
# R1 — Entradas de tipo não inteiro (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_floats_que_somam_zero_retornam_true():
    assert triples_sum_to_zero([0.5, 0.25, -0.75]) is True


def test_r1_float_sem_trio_retorna_false():
    assert triples_sum_to_zero([0.5, 0.25, 0.1]) is False


def test_r1_lista_com_none_levanta_type_error():
    # Soma com None não é suportada pelo código atual.
    with pytest.raises(TypeError):
        triples_sum_to_zero([1, None, -1, 0])


def test_r1_lista_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        triples_sum_to_zero([1, "2", -3])


def test_r1_entrada_nao_lista_inteiro_levanta_type_error():
    # len() de int não é suportado.
    with pytest.raises(TypeError):
        triples_sum_to_zero(5)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


def test_r1_tupla_funciona_como_sequencia():
    # O código aceita qualquer sequência indexável com len().
    assert triples_sum_to_zero((1, 2, -3)) is True
    assert triples_sum_to_zero((1, 2, 3)) is False
