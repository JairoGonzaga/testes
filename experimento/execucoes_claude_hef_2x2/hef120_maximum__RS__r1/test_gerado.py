import pytest
from alvo import maximum


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_docstring_com_duplicatas():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_docstring_k_igual_a_1():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


# ---------------------------------------------------------------------------
# R1 - Caminho if k == 0 (retorno antecipado com lista vazia)
# ---------------------------------------------------------------------------

def test_r1_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r1_k_zero_com_array_de_um_elemento():
    assert maximum([7], 0) == []


def test_r1_k_zero_com_array_vazio():
    assert maximum([], 0) == []


# ---------------------------------------------------------------------------
# R1 - Caminho k > 0 (ordenação e fatiamento arr[-k:])
# ---------------------------------------------------------------------------

def test_r1_k_um_retorna_maior_elemento_em_lista():
    assert maximum([5, 1, 9, 3], 1) == [9]


def test_r1_k_menor_que_len_retorna_k_maiores_em_ordem_crescente():
    assert maximum([10, 1, 7, 3, 8], 3) == [7, 8, 10]


def test_r1_k_igual_a_len_retorna_array_inteiro_ordenado():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_r1_k_igual_a_len_com_array_de_um_elemento():
    assert maximum([42], 1) == [42]


def test_r1_array_ja_ordenado_crescente():
    assert maximum([1, 2, 3, 4, 5], 2) == [4, 5]


def test_r1_array_ordenado_decrescente():
    assert maximum([5, 4, 3, 2, 1], 2) == [4, 5]


def test_r1_k_maior_que_zero_retorna_lista_de_tamanho_k():
    resultado = maximum([1, 2, 3, 4, 5, 6], 4)
    assert len(resultado) == 4
    assert resultado == [3, 4, 5, 6]


# ---------------------------------------------------------------------------
# R1 / Note 2 - Faixa de valores dos elementos [-1000, 1000]
# ---------------------------------------------------------------------------

def test_r1_valores_limite_inferior_e_superior():
    assert maximum([-1000, 1000], 2) == [-1000, 1000]


def test_r1_valores_negativos_apenas():
    assert maximum([-5, -1, -3, -2], 2) == [-2, -1]


def test_r1_valores_com_zero():
    assert maximum([0, -1, 1, 0], 2) == [0, 1]


# ---------------------------------------------------------------------------
# R1 / Note 1 - Tamanho do array em [1, 1000]
# ---------------------------------------------------------------------------

def test_r1_array_tamanho_minimo_1_k_1():
    assert maximum([0], 1) == [0]


def test_r1_array_tamanho_maximo_1000():
    arr = list(range(1000))
    resultado = maximum(arr, 3)
    assert resultado == [997, 998, 999]
    assert len(resultado) == 3


def test_r1_array_tamanho_maximo_1000_k_igual_a_len():
    arr = list(range(1000, 0, -1))
    resultado = maximum(arr, 1000)
    assert resultado == list(range(1, 1001))


# ---------------------------------------------------------------------------
# R1 / Note 3 - Limites de k: 0 <= k <= len(arr)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_k_zero_com_array_nao_vazio():
    assert maximum([9, 8, 7], 0) == []


def test_r1_limite_superior_k_igual_a_len():
    arr = [4, 2, 6]
    assert maximum(arr, len(arr)) == [2, 4, 6]


def test_r1_limite_k_um_abaixo_de_len():
    assert maximum([4, 2, 6], 2) == [4, 6]


# ---------------------------------------------------------------------------
# R1 - Comportamento de mutação do argumento de entrada (arr.sort())
# ---------------------------------------------------------------------------

def test_r1_arr_original_e_ordenado_in_place():
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]


def test_r1_arr_original_nao_mutado_quando_k_zero():
    arr = [3, 1, 2]
    maximum(arr, 0)
    assert arr == [3, 1, 2]


def test_r1_retorno_e_fatia_nova_nao_alias_do_arr():
    arr = [3, 1, 2]
    resultado = maximum(arr, 2)
    resultado.append(99)
    assert arr == [1, 2, 3]


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: não tratadas explicitamente)
# ---------------------------------------------------------------------------

def test_r1_k_negativo_retorna_fatia_com_indice_negativo():
    # arr[-k:] com k negativo gera fatia a partir do fim com índice positivo.
    assert maximum([1, 2, 3, 4], -1) == []


def test_r1_k_maior_que_len_retorna_array_inteiro():
    # arr[-k:] com |k| > len(arr) devolve o array inteiro ordenado.
    assert maximum([3, 1, 2], 10) == [1, 2, 3]


def test_r1_array_vazio_com_k_positivo_retorna_lista_vazia():
    assert maximum([], 2) == []


def test_r1_k_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        maximum([1, 2, 3], 1.5)


def test_r1_arr_nao_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        maximum((3, 1, 2), 2)
