import pytest
from alvo import maximum


# R1 — Retorna uma lista ordenada de tamanho k com os k maiores números de arr.

def test_r1_exemplo_1_com_negativos():
    # Exemplo 1 da docstring
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_com_valores_repetidos():
    # Exemplo 2 da docstring
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_k_igual_a_um():
    # Exemplo 3 da docstring
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_e_ordenado_crescente():
    arr = [10, 1, 7, 3, 9, 5]
    resultado = maximum(arr, 4)
    assert resultado == sorted(resultado)


def test_r1_resultado_tem_tamanho_k():
    arr = [5, 1, 4, 2, 3]
    assert len(maximum(arr, 3)) == 3


def test_r1_retorna_os_k_maiores_valores():
    arr = [5, 1, 4, 2, 3]
    assert maximum(arr, 3) == [3, 4, 5]


def test_r1_k_igual_a_len_arr_retorna_array_ordenado():
    arr = [3, -1, 2]
    assert maximum(arr, len(arr)) == [-1, 2, 3]


def test_r1_k_igual_a_zero_retorna_lista_vazia():
    # Fronteira inferior: 0 <= k
    assert maximum([1, 2, 3], 0) == []


def test_r1_array_de_um_elemento_com_k_um():
    # Fronteira mínima do tamanho do array (1)
    assert maximum([7], 1) == [7]


def test_r1_array_de_um_elemento_com_k_zero():
    assert maximum([7], 0) == []


def test_r1_elementos_nos_limites_de_valor():
    # Limites dos valores: [-1000, 1000]
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_r1_todos_os_elementos_negativos():
    assert maximum([-5, -1, -3, -2], 2) == [-2, -1]


def test_r1_todos_os_elementos_iguais():
    assert maximum([6, 6, 6, 6], 3) == [6, 6, 6]


def test_r1_array_grande_no_limite_de_tamanho():
    # Limite superior do tamanho do array (1000)
    arr = list(range(1000))
    assert maximum(arr, 5) == [995, 996, 997, 998, 999]


def test_r1_array_grande_com_k_igual_ao_tamanho_maximo():
    arr = list(range(-1000, 0))
    resultado = maximum(arr, 1000)
    assert resultado == sorted(arr)
    assert len(resultado) == 1000
