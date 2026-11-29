import pytest
from alvo import maximum


# R1 — Retorna uma lista ordenada com os k maiores números de arr.

def test_r1_example_1_k_igual_ao_tamanho():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_example_2_valores_repetidos():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_example_3_k_igual_a_1():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_e_ordenado_crescente():
    resultado = maximum([10, 1, 7, 3, 9], 3)
    assert resultado == [7, 9, 10]
    assert resultado == sorted(resultado)


def test_r1_retorna_os_k_maiores_de_array_desordenado():
    assert maximum([5, -10, 0, 8, 3, 2], 4) == [2, 3, 5, 8]


def test_r1_todos_negativos():
    assert maximum([-1, -5, -3, -2], 2) == [-2, -1]


def test_r1_valores_nos_limites_do_dominio():
    assert maximum([-1000, 1000, 0, -1000, 1000], 2) == [1000, 1000]


# R2 — k == 0 retorna lista vazia (ramo `if k == 0`).

def test_r2_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r2_k_zero_com_array_de_um_elemento():
    assert maximum([7], 0) == []


def test_r2_k_um_nao_cai_no_ramo_de_k_zero():
    # Fronteira: k == 1 deve retornar o maior elemento, não lista vazia.
    assert maximum([1, 2, 3], 1) == [3]


# R3 — Limite superior: k == len(arr) retorna o array inteiro ordenado.

def test_r3_k_igual_ao_tamanho_retorna_array_ordenado():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_r3_k_igual_ao_tamanho_array_de_um_elemento():
    assert maximum([42], 1) == [42]


def test_r3_k_um_less_que_tamanho_fronteira():
    assert maximum([3, 1, 2], 2) == [2, 3]


# R4 — Efeito colateral: arr é ordenado in-place (arr.sort()).

def test_r4_arr_original_e_ordenado_in_place():
    arr = [5, 1, 4]
    maximum(arr, 2)
    assert arr == [1, 4, 5]


def test_r4_arr_e_modificado_mesmo_com_k_zero():
    # Com k == 0 o retorno ocorre antes do sort: arr NÃO é modificado.
    arr = [5, 1, 4]
    maximum(arr, 0)
    assert arr == [5, 1, 4]


# R5 — Entradas inválidas / fora do contrato (comportamento atual do código).



def test_r5_k_maior_que_tamanho_retorna_array_inteiro_ordenado():
    # Fatiamento não levanta erro quando k > len(arr).
    assert maximum([2, 1], 5) == [1, 2]


def test_r5_array_vazio_com_k_zero_retorna_lista_vazia():
    assert maximum([], 0) == []


def test_r5_array_vazio_com_k_positivo_retorna_lista_vazia():
    assert maximum([], 3) == []


def test_r5_arr_nao_lista_levanta_erro():
    with pytest.raises(AttributeError):
        maximum((3, 1, 2), 2)
