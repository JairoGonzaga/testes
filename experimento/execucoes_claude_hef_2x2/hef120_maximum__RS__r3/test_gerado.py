import pytest
from alvo import maximum


# R1 — Retorna uma lista ordenada com os k maiores números de arr.

def test_r1_exemplo_1_docstring():
    # Exemplo 1 da especificação
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_docstring_com_duplicatas():
    # Exemplo 2 da especificação: elementos repetidos são preservados
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_docstring_k_igual_a_1():
    # Exemplo 3 da especificação
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_e_ordenado_crescente():
    arr = [10, -5, 3, 7, 0, 7, -2]
    resultado = maximum(list(arr), 4)
    assert resultado == sorted(resultado)


def test_r1_resultado_tem_tamanho_k():
    arr = [1, 2, 3, 4, 5, 6]
    for k in range(0, len(arr) + 1):
        assert len(maximum(list(arr), k)) == k


def test_r1_k_igual_a_len_arr_retorna_todos_ordenados():
    arr = [5, -1, 3, 0]
    assert maximum(list(arr), len(arr)) == [-1, 0, 3, 5]


def test_r1_seleciona_os_maiores_valores_nao_os_menores():
    arr = [100, 1, 2, 3, 4]
    assert maximum(list(arr), 2) == [4, 100]


def test_r1_elementos_com_sinal_misto():
    assert maximum([-1000, 1000, 0, -1, 1], 3) == [0, 1, 1000]


def test_r1_todos_negativos():
    assert maximum([-10, -20, -3, -7], 2) == [-7, -3]


def test_r1_todos_iguais():
    assert maximum([9, 9, 9, 9], 3) == [9, 9, 9]


def test_r1_valores_limite_de_faixa():
    assert maximum([-1000, 1000], 1) == [1000]
    assert maximum([-1000, 1000], 2) == [-1000, 1000]


def test_r1_arr_de_um_elemento():
    assert maximum([42], 1) == [42]


def test_r1_arr_com_zero_e_k_zero_retorna_lista_vazia():
    assert maximum([0], 0) == []


# R2 — k == 0 retorna lista vazia (caminho do if k == 0).

def test_r2_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r2_k_zero_com_arr_vazio():
    assert maximum([], 0) == []


def test_r2_k_zero_com_valores_negativos():
    assert maximum([-5, -6, -7], 0) == []


def test_r2_k_um_nao_cai_no_ramo_de_k_zero():
    # Fronteira logo acima de k == 0
    assert maximum([3, 1, 2], 1) == [3]


# R3 — Caminho de k > 0: ordena arr e fatia os últimos k elementos.

def test_r3_fatia_dos_ultimos_k_elementos_apos_ordenacao():
    assert maximum([1, 5, 2, 4, 3], 3) == [3, 4, 5]


def test_r3_entrada_ja_ordenada():
    assert maximum([1, 2, 3, 4, 5], 2) == [4, 5]


def test_r3_entrada_em_ordem_decrescente():
    assert maximum([5, 4, 3, 2, 1], 2) == [4, 5]


# R4 — arr é ordenado in place (efeito colateral observável).

def test_r4_arr_original_e_ordenado_in_place():
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]


def test_r4_arr_nao_e_modificado_alem_da_ordenacao():
    arr = [-3, 2, 1, 2, -1, -2, 1]
    maximum(arr, 1)
    assert sorted(arr) == sorted([-3, 2, 1, 2, -1, -2, 1])
    assert arr == sorted(arr)


def test_r4_k_zero_nao_ordena_arr_in_place():
    # O if k == 0 retorna antes do arr.sort(): arr permanece intacto
    arr = [3, 1, 2]
    resultado = maximum(arr, 0)
    assert resultado == []
    assert arr == [3, 1, 2]


# R5 — Tratamento de k fora da faixa válida (0 <= k <= len(arr)).

def test_r5_k_maior_que_len_arr_retorna_todos_ordenados():
    # Comportamento atual: arr[-k:] com k > len(arr) devolve a lista inteira
    arr = [2, 1]
    assert maximum(list(arr), 5) == [1, 2]


def test_r5_k_negativo_fatia_do_final_comportamento_atual():
    # Comportamento atual: k < 0 cai no ramo de fatiamento (arr[-k:] com k negativo)
    # e não no ramo k == 0; o resultado é um fatiamento inesperado.
    arr = [1, 2, 3, 4]
    assert maximum(list(arr), -1) == []


def test_r5_k_negativo_nao_levanta_excecao():
    assert isinstance(maximum([1, 2, 3], -2), list)


# Entradas inválidas / tipos

def test_r6_arr_vazio_com_k_positivo_retorna_lista_vazia():
    # Comportamento atual: arr[-k:] sobre lista vazia devolve []
    assert maximum([], 3) == []


def test_r6_arr_vazio_com_k_zero():
    assert maximum([], 0) == []


def test_r6_k_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        maximum([1, 2, 3], 1.5)


def test_r6_k_none_levanta_type_error():
    with pytest.raises(TypeError):
        maximum([1, 2, 3], None)


def test_r6_arr_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        maximum(None, 1)
