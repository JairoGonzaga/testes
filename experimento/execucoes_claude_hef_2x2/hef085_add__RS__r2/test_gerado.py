import pytest
from alvo import add


# R1: soma dos elementos pares presentes em índices ímpares

def test_r1_exemplo_da_docstring():
    # Índice 1 = 2 (par, soma), índice 3 = 7 (ímpar, ignorado)
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_com_um_elemento_retorna_zero():
    # range(1, 1, 2) é vazio: nenhum índice ímpar
    assert add([4]) == 0


def test_r1_lista_com_dois_elementos_par_no_indice_1():
    assert add([1, 2]) == 2


def test_r1_lista_com_dois_elementos_impar_no_indice_1():
    assert add([2, 3]) == 0


def test_r1_apenas_indices_pares_nao_sao_somados():
    # Elementos pares em índices pares (0, 2, 4) são ignorados
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_somente_indices_impares_pares_sao_somados():
    # Índices 1, 3, 5 = 2, 4, 6 (todos pares)
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_r1_indices_impares_mistos_par_e_impar():
    # Índices ímpares: 1->2 (par), 3->3 (ímpar), 5->6 (par)
    assert add([9, 2, 9, 3, 9, 6]) == 8


def test_r1_valores_negativos_pares_no_indice_impar():
    # -2 % 2 == 0 em Python, portanto é somado
    assert add([0, -2, 0, -4]) == -6


def test_r1_negativo_impar_no_indice_impar_ignorado():
    # -3 % 2 == 1 em Python, portanto é ignorado
    assert add([0, -3]) == 0


def test_r1_zero_no_indice_impar_e_somado():
    # 0 % 2 == 0, contribui com 0 para a soma
    assert add([5, 0]) == 0


def test_r1_zero_no_indice_impar_com_outros_pares():
    assert add([5, 0, 5, 4]) == 4


def test_r1_lista_com_todos_pares_indice_impar_soma_apenas_impares_posicoes():
    assert add([2, 4, 6, 8, 10]) == 12


def test_r1_lista_longa_com_padrao_misto():
    lst = list(range(1, 11))  # [1..10]
    # índices ímpares: 1,3,5,7,9 -> valores 2,4,6,8,10 (todos pares)
    assert add(lst) == 30


def test_r1_resultado_depende_apenas_da_paridade_do_indice_impar():
    # Mesmo valor par em índice par não entra
    assert add([8, 1]) == 0
    assert add([1, 8]) == 8


def test_r1_lista_vazia_levanta_indexerror_ou_zero():
    # O código não trata lista vazia explicitamente: range(1, 0, 2) é vazio,
    # portanto retorna 0 (sum([]) == 0).
    assert add([]) == 0


def test_r1_retorno_e_inteiro():
    resultado = add([0, 2, 0, 4])
    assert isinstance(resultado, int)
    assert resultado == 6
