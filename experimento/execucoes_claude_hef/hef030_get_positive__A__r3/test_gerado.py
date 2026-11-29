import pytest

from alvo import get_positive


# R1 — Retorna apenas os números positivos da lista, preservando a ordem original.

def test_r1_exemplo_da_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_da_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_somente_negativos_retorna_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_somente_positivos_retorna_todos_na_mesma_ordem():
    assert get_positive([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_zero_nao_e_positivo():
    assert get_positive([0]) == []


def test_r1_zero_removido_entre_positivos_e_negativos():
    assert get_positive([0, 1, 0, -1, 0, 2]) == [1, 2]


def test_r1_preserva_ordem_original():
    assert get_positive([3, -1, 1, -2, 2]) == [3, 1, 2]


def test_r1_preserva_repeticoes():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_r1_fronteira_menor_inteiro_positivo_e_1():
    assert get_positive([-1, 1]) == [1]


def test_r1_fronteira_menos_zero_nao_e_positivo():
    assert get_positive([-0, 0, 1]) == [1]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -4, 5]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_resultado_e_nova_lista():
    entrada = [1, 2, 3]
    resultado = get_positive(entrada)
    assert resultado is not entrada
