import pytest
from alvo import maximum


# R1 — Retorna uma lista ordenada (crescente) com os k maiores números de arr.

def test_r1_exemplo_1_com_negativos():
    # Exemplo 1 da docstring
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_com_valores_repetidos():
    # Exemplo 2 da docstring: valores repetidos são mantidos
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_k_igual_a_1():
    # Exemplo 3 da docstring
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_e_ordenado_crescente():
    resultado = maximum([10, 1, 7, 3, 9, 5], 4)
    assert resultado == sorted(resultado)


def test_r1_retorna_os_k_maiores_valores():
    arr = [5, 1, 9, 3, 7, 2]
    assert maximum(arr, 3) == [5, 7, 9]


def test_r1_retorna_lista_de_comprimento_k():
    arr = [1, 2, 3, 4, 5, 6]
    for k in range(len(arr) + 1):
        assert len(maximum(arr, k)) == k


def test_r1_nao_modifica_o_array_original():
    arr = [3, 1, 2]
    copia = list(arr)
    maximum(arr, 2)
    assert arr == copia


# R1 (fronteira) — k = 0 e k = len(arr), conforme nota 3 (0 <= k <= len(arr))

def test_r1_fronteira_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r1_fronteira_k_igual_ao_tamanho_retorna_array_ordenado():
    arr = [3, -1, 2]
    assert maximum(arr, len(arr)) == sorted(arr)


def test_r1_fronteira_array_de_um_elemento_com_k_1():
    assert maximum([-7], 1) == [-7]


def test_r1_fronteira_array_de_um_elemento_com_k_0():
    assert maximum([-7], 0) == []


# R1 (fronteira de valores) — elementos nos limites [-1000, 1000]

def test_r1_fronteira_valores_extremos_do_intervalo():
    arr = [-1000, 1000, 0]
    assert maximum(arr, 2) == [0, 1000]


def test_r1_fronteira_todos_os_valores_minimos():
    assert maximum([-1000, -1000, -1000], 2) == [-1000, -1000]


# R1 (fronteira de tamanho) — array de tamanho máximo 1000

def test_r1_fronteira_tamanho_maximo_do_array():
    arr = list(range(1000))
    assert maximum(arr, 3) == [997, 998, 999]


# Entradas inválidas: as regras não definem o comportamento para k fora de [0, len(arr)],
# portanto não há asserções sobre esses casos.
