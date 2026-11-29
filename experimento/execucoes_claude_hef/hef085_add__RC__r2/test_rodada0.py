import pytest
from alvo import add


# R1: soma dos elementos pares em índices ímpares

def test_r1_exemplo_da_docstring():
    # Índice 1 = 2 (par, soma), índice 3 = 7 (ímpar, ignora)
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_de_um_elemento_retorna_zero():
    # range(1, 1, 2) é vazio -> sum([]) == 0
    assert add([5]) == 0


def test_r1_lista_de_dois_elementos_par_no_indice_1():
    assert add([1, 4]) == 4


def test_r1_lista_de_dois_elementos_impar_no_indice_1_retorna_zero():
    assert add([4, 3]) == 0


def test_r1_apenas_indices_pares_nao_sao_somados():
    # Elementos pares em índices pares (0, 2) são ignorados
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_todos_indices_impares_pares_somados():
    # Índices ímpares: 1, 3, 5 -> valores 2, 4, 6 (todos pares)
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_r1_todos_indices_impares_impares_retornam_zero():
    assert add([0, 1, 0, 3, 0, 5]) == 0


def test_r1_mistura_pares_e_impares_nos_indices_impares():
    # Índices ímpares: 1->3 (ignora), 3->8 (soma), 5->5 (ignora), 7->10 (soma)
    assert add([9, 3, 9, 8, 9, 5, 9, 10]) == 18


def test_r1_zero_no_indice_impar_e_par_e_somado():
    # 0 % 2 == 0 -> entra na soma
    assert add([7, 0]) == 0
    assert add([7, 0, 7, 4]) == 4


def test_r1_negativos_pares_no_indice_impar_sao_somados():
    # -2 % 2 == 0 em Python -> entra na soma
    assert add([1, -2, 1, -4]) == -6


def test_r1_negativo_impar_no_indice_impar_nao_e_somado():
    # -3 % 2 == 1 -> não entra na soma
    assert add([1, -3]) == 0


def test_r1_misto_negativos_e_positivos():
    # Índices ímpares: -2 (par, soma), 3 (ímpar, ignora), 10 (par, soma)
    assert add([5, -2, 5, 3, 5, 10]) == 8


def test_r1_valores_grandes_pares():
    assert add([0, 10**9, 0, 10**9]) == 2 * 10**9


def test_r1_valores_grandes_impares_ignorados():
    assert add([0, 10**9 + 1]) == 0


def test_r1_lista_longa_com_padrao_alternado():
    lst = list(range(100))
    # Índices ímpares 1,3,...,99 têm valores ímpares (2k+1) -> nenhum par
    assert add(lst) == 0
    lst2 = [0 if i % 2 == 0 else 2 for i in range(100)]
    assert add(lst2) == 2 * 50


def test_r1_lista_vazia_levanta_erro_ou_retorna_zero():
    # Entrada fora da especificação (lista não vazia). O código atual
    # não levanta exceção: range(1, 0, 2) é vazio -> retorna 0.
    assert add([]) == 0


def test_r1_nao_modifica_a_lista_de_entrada():
    lst = [4, 2, 6, 7]
    add(lst)
    assert lst == [4, 2, 6, 7]


def test_r1_resultado_e_inteiro():
    assert isinstance(add([4, 2, 6, 7]), int)
