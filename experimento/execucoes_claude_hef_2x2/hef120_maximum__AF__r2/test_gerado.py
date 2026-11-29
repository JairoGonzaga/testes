import pytest
from alvo import maximum


# R1 — Retorna uma lista ordenada de tamanho k com os k maiores números de arr.

def test_r1_exemplo_1_com_negativos():
    # Exemplo 1 da docstring
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_com_valores_repetidos():
    # Exemplo 2 da docstring
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_k_igual_a_1():
    # Exemplo 3 da docstring
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_tem_tamanho_k():
    arr = [10, 3, 7, 1, 9, 4]
    for k in range(0, len(arr) + 1):
        assert len(maximum(arr, k)) == k


def test_r1_resultado_esta_ordenado_crescentemente():
    arr = [5, -2, 8, 0, 3, 8, -7]
    result = maximum(arr, 4)
    assert result == sorted(result)


def test_r1_retorna_os_k_maiores_elementos():
    arr = [1, 9, -5, 3, 7, 2]
    assert maximum(arr, 3) == [3, 7, 9]


def test_r1_nao_modifica_a_entrada_em_sentido_de_conteudo_esperado():
    # Verifica que o resultado depende apenas do conteúdo de arr
    arr = [2, 8, 5]
    assert maximum(arr, 2) == [5, 8]


# R1 / Note 3 — Fronteiras de k: 0 <= k <= len(arr)

def test_r1_fronteira_k_igual_a_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r1_fronteira_k_igual_a_len_arr_retorna_todos_ordenados():
    arr = [3, -1, 2]
    assert maximum(arr, len(arr)) == [-1, 2, 3]


def test_r1_fronteira_k_igual_a_len_arr_com_um_elemento():
    assert maximum([42], 1) == [42]


def test_r1_fronteira_k_zero_com_um_elemento():
    assert maximum([42], 0) == []


# Note 1 — Tamanho de arr em [1, 1000]

def test_r1_fronteira_arr_tamanho_minimo_1():
    assert maximum([-1000], 1) == [-1000]


def test_r1_fronteira_arr_tamanho_maximo_1000():
    arr = list(range(-500, 500))  # 1000 elementos, valores em [-500, 499]
    assert len(arr) == 1000
    result = maximum(arr, 10)
    assert result == list(range(490, 500))


# Note 2 — Elementos em [-1000, 1000]

def test_r1_fronteira_valores_extremos_do_intervalo():
    arr = [-1000, 1000, 0, -1, 1]
    assert maximum(arr, 2) == [1, 1000]


def test_r1_fronteira_todos_valores_minimos():
    arr = [-1000, -1000, -1000]
    assert maximum(arr, 2) == [-1000, -1000]


def test_r1_fronteira_todos_valores_maximos():
    arr = [1000, 1000, 1000]
    assert maximum(arr, 3) == [1000, 1000, 1000]


# R1 — Casos com valores repetidos

def test_r1_valores_repetidos_sao_contados_individualmente():
    arr = [5, 5, 5, 1]
    assert maximum(arr, 3) == [5, 5, 5]
