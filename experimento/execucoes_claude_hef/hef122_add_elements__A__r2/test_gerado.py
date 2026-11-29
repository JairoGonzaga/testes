import pytest
from alvo import add_elements


# R1 — Soma dos elementos com no máximo dois dígitos entre os primeiros k elementos

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: 21 + 3 (111 e 4000 têm mais de dois dígitos)
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_apenas_primeiro_elemento_de_dois_digitos():
    assert add_elements([42, 500, 600], 1) == 42


def test_r1_apenas_primeiro_elemento_com_mais_de_dois_digitos():
    assert add_elements([100, 5, 6], 1) == 0


def test_r1_todos_elementos_com_no_maximo_dois_digitos():
    assert add_elements([1, 2, 3, 4, 5], 5) == 15


def test_r1_nenhum_elemento_com_no_maximo_dois_digitos_na_janela():
    assert add_elements([100, 200, 300, 4, 5], 3) == 0


def test_r1_soma_considera_somente_primeiros_k_elementos():
    # Elementos após a posição k não devem entrar na soma
    arr = [1, 2, 3, 40, 50]
    assert add_elements(arr, 2) == 3
    assert add_elements(arr, 3) == 6


def test_r1_inclui_elementos_negativos_com_no_maximo_dois_digitos():
    # -99 tem dois dígitos (em valor absoluto); -100 tem três
    assert add_elements([-99, 5, -100], 3) == -94


def test_r1_inclui_zero():
    assert add_elements([0, 0, 0], 3) == 0
    assert add_elements([0, 50, 200], 2) == 50


# R1 — Valores-limite de tamanho do array e de k

def test_r1_limite_len_arr_minimo_um_elemento():
    # 1 <= len(arr): array com um único elemento, k = 1
    assert add_elements([7], 1) == 7


def test_r1_limite_len_arr_minimo_com_elemento_de_tres_digitos():
    assert add_elements([123], 1) == 0


def test_r1_limite_len_arr_maximo_100_elementos():
    # len(arr) = 100: todos com dois dígitos, k = len(arr)
    arr = [10] * 100
    assert add_elements(arr, 100) == 1000


def test_r1_limite_k_minimo_um():
    # 1 <= k
    assert add_elements([9, 99, 999], 1) == 9


def test_r1_limite_k_igual_ao_tamanho_do_array():
    # k = len(arr): considera o array inteiro
    arr = [1, 22, 333, 4]
    assert add_elements(arr, len(arr)) == 27  # 1 + 22 + 4


def test_r1_limite_k_igual_ao_tamanho_com_todos_fora_da_regra():
    arr = [100, 200, 300]
    assert add_elements(arr, len(arr)) == 0
