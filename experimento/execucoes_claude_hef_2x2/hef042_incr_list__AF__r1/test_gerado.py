import pytest

from alvo import incr_list


# R1 — Retorna uma lista com cada elemento incrementado em 1.

def test_r1_exemplo_da_docstring_simples():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_com_repeticoes_e_valor_grande():
    entrada = [5, 3, 5, 2, 3, 3, 9, 0, 123]
    esperado = [6, 4, 6, 3, 4, 4, 10, 1, 124]
    assert incr_list(entrada) == esperado


def test_r1_lista_vazia_retorna_lista_vazia():
    assert incr_list([]) == []


def test_r1_elemento_unico():
    assert incr_list([7]) == [8]


def test_r1_elemento_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_numeros_negativos_sao_incrementados_em_um():
    assert incr_list([-1, -5, 0, 4]) == [0, -4, 1, 5]


def test_r1_tamanho_da_lista_e_preservado():
    entrada = [10, 20, 30, 40]
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_ordem_dos_elementos_e_preservada():
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_valores_repetidos_sao_todos_incrementados():
    assert incr_list([2, 2, 2]) == [3, 3, 3]
