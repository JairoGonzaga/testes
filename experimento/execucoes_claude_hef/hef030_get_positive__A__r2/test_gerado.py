import pytest

from alvo import get_positive


# R1 — Retorna apenas os números positivos da lista, preservando a ordem original.

def test_r1_exemplo_da_docstring_primeiro():
    # Exemplo 1 da docstring
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_da_docstring_segundo():
    # Exemplo 2 da docstring: zero e negativos são removidos, duplicatas são mantidas
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_somente_negativos_retorna_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_somente_positivos_retorna_todos():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_zero_nao_e_positivo():
    assert get_positive([0]) == []
    assert get_positive([0, 0, 0]) == []


def test_r1_zero_removido_entre_positivos():
    assert get_positive([1, 0, 2]) == [1, 2]


def test_r1_preserva_ordem_original():
    assert get_positive([3, -1, 1, -2, 2]) == [3, 1, 2]


def test_r1_preserva_duplicatas():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_r1_valores_limite_proximos_de_zero():
    assert get_positive([-1, 0, 1]) == [1]


def test_r1_valores_decimais_positivos():
    assert get_positive([0.5, -0.5, 1.25]) == [0.5, 1.25]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -4, 5]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = get_positive(entrada)
    assert resultado is not entrada
