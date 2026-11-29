import pytest
from alvo import maximum


# R1 — Retorna uma lista ordenada com os k maiores números de arr.

def test_r1_exemplo_1_docstring():
    # Exemplo 1 da docstring
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_docstring_com_repetidos():
    # Exemplo 2 da docstring: valores repetidos são preservados
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_docstring_k_igual_a_1():
    # Exemplo 3 da docstring
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_e_ordenado_crescente():
    arr = [10, 3, 7, 1, 9, 5]
    assert maximum(arr, 4) == [5, 7, 9, 10]


def test_r1_resultado_tem_tamanho_k():
    arr = [1, 2, 3, 4, 5, 6, 7]
    assert len(maximum(arr, 3)) == 3


# R1 / caminho if k == 0 — 0 <= k <= len(arr), incluindo o limite inferior

def test_r1_k_zero_retorna_lista_vazia():
    # Caminho "if k == 0" verdadeiro
    assert maximum([1, 2, 3], 0) == []


def test_r1_k_zero_com_arr_vazio():
    assert maximum([], 0) == []


def test_r1_k_zero_com_um_elemento():
    assert maximum([-1000], 0) == []


# R1 — Limite superior: k == len(arr) retorna o array inteiro ordenado

def test_r1_k_igual_ao_tamanho_retorna_todo_arr_ordenado():
    arr = [3, -1, 2]
    assert maximum(arr, 3) == [-1, 2, 3]


def test_r1_k_igual_ao_tamanho_com_um_elemento():
    assert maximum([7], 1) == [7]


# Limites de tamanho e de valores (Notas 1 e 2)

def test_r1_menor_tamanho_valido_um_elemento_k_um():
    assert maximum([5], 1) == [5]


def test_r1_valores_nos_extremos_do_intervalo():
    # Nota 2: elementos em [-1000, 1000]
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_r1_todos_valores_nos_extremos_negativo_e_positivo():
    assert maximum([-1000, -1000, 1000, 1000], 2) == [1000, 1000]


def test_r1_k_um_retorna_o_maximo_com_negativos():
    assert maximum([-5, -2, -9], 1) == [-2]


def test_r1_k_um_com_todos_iguais():
    assert maximum([4, 4, 4], 1) == [4]


def test_r1_array_grande_no_limite_de_tamanho():
    # Nota 1: tamanho até 1000
    arr = list(range(1000))
    assert maximum(arr, 3) == [997, 998, 999]


def test_r1_array_grande_k_igual_ao_maximo_de_tamanho():
    arr = list(range(1000, 0, -1))  # 1000 ... 1 (valores de 1 a 1000)
    resultado = maximum(arr, 1000)
    assert resultado == list(range(1, 1001))
    assert len(resultado) == 1000


# Mutação do argumento de entrada (comportamento atual: arr.sort() é in-place)

def test_r1_ordena_arr_in_place_como_efeito_colateral():
    # Comportamento atual: a função ordena a lista recebida
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]


# Entradas com valores repetidos e mistos

def test_r1_repetidos_com_k_parcial():
    assert maximum([1, 1, 2, 2, 3, 3], 3) == [2, 3, 3]


def test_r1_mistura_negativos_e_positivos_k_dois():
    assert maximum([-10, 5, -1, 8, 0], 2) == [5, 8]


# Entradas inválidas: o código atual não as valida explicitamente.
# Fixamos o comportamento atual (exceções nativas do Python).



def test_r1_k_maior_que_tamanho_retorna_arr_inteiro_ordenado():
    # Fora do contrato (k <= len(arr)), mas o comportamento atual é fatiar
    assert maximum([3, 1, 2], 10) == [1, 2, 3]


def test_r1_arr_vazio_com_k_positivo_retorna_lista_vazia():
    # Fora do contrato (len(arr) >= 1), comportamento atual: fatia vazia
    assert maximum([], 1) == []
