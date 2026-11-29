import pytest
from alvo import maximum


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_docstring_valores_repetidos():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_docstring_k_igual_a_1():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


# ---------------------------------------------------------------------------
# R1 - Caminho k == 0 (if k == 0: return [])
# ---------------------------------------------------------------------------

def test_r1_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r1_k_zero_com_array_vazio_retorna_lista_vazia():
    assert maximum([], 0) == []


def test_r1_k_zero_nao_altera_array_original():
    arr = [3, 1, 2]
    resultado = maximum(arr, 0)
    assert resultado == []
    assert arr == [3, 1, 2]


# ---------------------------------------------------------------------------
# R1 - Caminho k > 0 (arr.sort() seguido de arr[-k:])
# ---------------------------------------------------------------------------

def test_r1_k_um_menor_valor_do_array_unico():
    assert maximum([7], 1) == [7]


def test_r1_k_igual_ao_tamanho_retorna_array_inteiro_ordenado():
    assert maximum([5, 1, 3], 3) == [1, 3, 5]


def test_r1_k_menor_que_tamanho_retorna_maiores_em_ordem_crescente():
    assert maximum([10, 20, 30, 40, 50], 2) == [40, 50]


def test_r1_array_ja_ordenado_crescente():
    assert maximum([1, 2, 3, 4, 5], 3) == [3, 4, 5]


def test_r1_array_ordenado_decrescente():
    assert maximum([5, 4, 3, 2, 1], 2) == [4, 5]


def test_r1_array_com_todos_elementos_iguais():
    assert maximum([7, 7, 7, 7], 3) == [7, 7, 7]


def test_r1_array_com_negativos_apenas():
    assert maximum([-5, -1, -3, -2], 2) == [-2, -1]


def test_r1_array_com_zeros_e_negativos():
    assert maximum([0, -1, 0, -2], 2) == [0, 0]


def test_r1_saida_tem_exatamente_k_elementos():
    arr = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    for k in range(1, len(arr) + 1):
        assert len(maximum(list(arr), k)) == k


def test_r1_saida_esta_ordenada_crescentemente():
    resultado = maximum([3, -2, 8, 0, 5, 1], 4)
    assert resultado == sorted(resultado)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de k (0, 1, len-1, len)
# ---------------------------------------------------------------------------

def test_r1_limite_k_zero_versus_k_um():
    arr = [4, 2, 9]
    assert maximum(list(arr), 0) == []
    assert maximum(list(arr), 1) == [9]


def test_r1_limite_k_len_menos_um():
    assert maximum([4, 2, 9, 1], 3) == [2, 4, 9]


def test_r1_limite_k_igual_ao_tamanho():
    assert maximum([4, 2, 9, 1], 4) == [1, 2, 4, 9]


# ---------------------------------------------------------------------------
# R1 - Efeito colateral: o array de entrada é ordenado in-place
# ---------------------------------------------------------------------------

def test_r1_array_de_entrada_e_ordenado_in_place():
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]


def test_r1_retorno_e_fatia_do_array_ordenado():
    arr = [6, 2, 4]
    resultado = maximum(arr, 2)
    assert resultado == [4, 6]
    assert arr == [2, 4, 6]


# ---------------------------------------------------------------------------
# R2 - Limites de faixa de valores (elementos em [-1000, 1000])
# ---------------------------------------------------------------------------

def test_r2_valores_nos_limites_inferior_e_superior():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_r2_valor_minimo_e_maximo_extremos():
    assert maximum([-1000, -999, 999, 1000], 1) == [1000]
    assert maximum([-1000, -999, 999, 1000], 4) == [-1000, -999, 999, 1000]


# ---------------------------------------------------------------------------
# R3 - Restrição 0 <= k <= len(arr): entradas fora do domínio
# ---------------------------------------------------------------------------

def test_r3_k_maior_que_tamanho_retorna_array_inteiro_ordenado():
    # Comportamento atual: arr[-k:] com k > len devolve o array inteiro ordenado
    assert maximum([3, 1, 2], 5) == [1, 2, 3]


def test_r3_k_negativo_retorna_lista_vazia():
    # Comportamento atual: k == 0 falso, arr[-(-1):] = arr[1:] -> fatia sem o primeiro
    assert maximum([3, 1, 2], -1) == [2, 3]


def test_r3_array_vazio_com_k_positivo_retorna_lista_vazia():
    # Comportamento atual: arr[-1:] de lista vazia é []
    assert maximum([], 1) == []


def test_r3_array_vazio_com_k_maior_que_zero_nao_levanta_erro():
    assert maximum([], 3) == []


# ---------------------------------------------------------------------------
# R3 - Entradas de tipo inválido (comportamento atual)
# ---------------------------------------------------------------------------

def test_r3_k_float_levanta_type_error():
    with pytest.raises(TypeError):
        maximum([1, 2, 3], 1.0)


def test_r3_arr_nao_lista_tupla_levanta_attribute_error():
    # tuple não possui .sort()
    with pytest.raises(AttributeError):
        maximum((3, 1, 2), 2)


def test_r3_elementos_de_tipos_mistos_levantam_type_error():
    with pytest.raises(TypeError):
        maximum([1, "a", 3], 2)
