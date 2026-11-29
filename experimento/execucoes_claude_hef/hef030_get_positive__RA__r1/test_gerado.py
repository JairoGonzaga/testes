"""Testes de regressão para get_positive.

Fixam o comportamento atual: retorna apenas os elementos estritamente
maiores que zero, preservando a ordem original e as repetições.
"""
import pytest

from alvo import get_positive


# R1 — Exemplos da docstring

def test_r1_exemplo_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


# R1 — Caminho do if (e > 0) verdadeiro / falso

def test_r1_todos_positivos_sao_mantidos():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_todos_nao_positivos_resultam_em_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_mistura_de_positivos_e_negativos():
    assert get_positive([-5, 4, -3, 2]) == [4, 2]


# R1 — Valores-limite de e > 0

def test_r1_zero_e_excluido():
    assert get_positive([0]) == []


def test_r1_zero_entre_positivos_e_excluido():
    assert get_positive([1, 0, 2]) == [1, 2]


def test_r1_menos_um_e_excluido():
    assert get_positive([-1]) == []


def test_r1_um_e_incluido():
    assert get_positive([1]) == [1]


def test_r1_menor_float_positivo_e_incluido():
    assert get_positive([0.0001]) == [0.0001]


def test_r1_negativo_proximo_de_zero_e_excluido():
    assert get_positive([-0.0001]) == []


def test_r1_zero_float_e_excluido():
    assert get_positive([0.0]) == []


def test_r1_negativo_zero_float_e_excluido():
    assert get_positive([-0.0]) == []


# R1 — Casos de contorno da lista

def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_elemento_unico_positivo():
    assert get_positive([7]) == [7]


def test_r1_elemento_unico_nao_positivo():
    assert get_positive([-7]) == []


def test_r1_preserva_ordem_original():
    assert get_positive([3, -1, 1, -2, 2]) == [3, 1, 2]


def test_r1_preserva_repeticoes():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -3, 4]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = get_positive(entrada)
    assert resultado is not entrada


# R1 — Tipos numéricos

def test_r1_floats_positivos_e_negativos():
    assert get_positive([1.5, -2.5, 0.5]) == [1.5, 0.5]


def test_r1_inteiros_grandes():
    assert get_positive([10**12, -10**12]) == [10**12]


def test_r1_mistura_int_e_float():
    assert get_positive([1, 2.0, -3, -4.0]) == [1, 2.0]


# R1 — Entradas inválidas (comportamento atual: propaga o erro do Python)

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        get_positive(None)


def test_r1_elemento_nao_comparavel_levanta_type_error():
    with pytest.raises(TypeError):
        get_positive([1, "a", 2])


def test_r1_string_levanta_type_error_ao_comparar_com_int():
    # Iterar sobre string produz caracteres; "a" > 0 não é suportado.
    with pytest.raises(TypeError):
        get_positive("abc")
