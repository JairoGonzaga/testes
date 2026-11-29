import pytest
from alvo import add


# R1 — soma dos elementos pares em índices ímpares

def test_r1_exemplo_da_docstring():
    # Exemplo documentado: índice 1 = 2 (par, soma), índice 3 = 7 (ímpar, ignorado)
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_de_um_elemento_retorna_zero():
    # range(1, 1, 2) é vazio: nenhum índice ímpar existe
    assert add([10]) == 0


def test_r1_lista_de_dois_elementos_par_no_indice_1():
    assert add([1, 4]) == 4


def test_r1_lista_de_dois_elementos_impar_no_indice_1():
    assert add([4, 3]) == 0


def test_r1_somente_indices_pares_nao_contam():
    # Elementos pares em índices pares (0, 2, 4) são ignorados
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_indices_impares_todos_pares():
    # índices 1, 3, 5 com valores pares
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_r1_indices_impares_todos_impares():
    # índices 1, 3, 5 com valores ímpares
    assert add([0, 1, 0, 3, 0, 5]) == 0


def test_r1_mistura_pares_e_impares_nos_indices_impares():
    # índice 1=2 (soma), índice 3=3 (ignora), índice 5=8 (soma)
    assert add([9, 2, 9, 3, 9, 8]) == 10


def test_r1_zero_e_considerado_par():
    # 0 % 2 == 0 -> entra na soma com valor 0
    assert add([5, 0]) == 0
    assert add([5, 0, 5, 4]) == 4


def test_r1_negativos_pares_nos_indices_impares():
    # -2 % 2 == 0 em Python -> considerado par
    assert add([1, -2, 1, -4]) == -6


def test_r1_negativos_impares_nos_indices_impares():
    # -3 % 2 == 1 -> ignorado
    assert add([1, -3, 1, -5]) == 0


def test_r1_negativos_e_positivos_misturados():
    # índice 1=-2 (soma), índice 3=5 (ignora), índice 5=6 (soma)
    assert add([0, -2, 0, 5, 0, 6]) == 4


def test_r1_lista_com_comprimento_par_ultimo_indice_impar_incluido():
    # len=4: índices ímpares 1 e 3 são avaliados
    assert add([0, 2, 0, 4]) == 6


def test_r1_lista_com_comprimento_impar_ultimo_indice_par_nao_incluido():
    # len=5: índices ímpares 1 e 3; índice 4 (par) não é avaliado
    assert add([0, 2, 0, 4, 100]) == 6


def test_r1_valores_grandes():
    assert add([0, 10**9, 0, 10**9]) == 2 * 10**9


def test_r1_repetidos_pares_nos_indices_impares():
    assert add([0, 4, 0, 4, 0, 4]) == 12


def test_r1_nao_modifica_a_lista_original():
    lst = [4, 2, 6, 7]
    add(lst)
    assert lst == [4, 2, 6, 7]


def test_r1_resultado_independe_de_valores_nos_indices_pares():
    assert add([100, 2, -100, 2]) == add([0, 2, 0, 2]) == 4


# Entradas inválidas (comportamento atual do código)

def test_r1_entrada_vazia_levanta_erro_ou_retorna_zero():
    # Código atual: range(1, 0, 2) é vazio -> retorna sum([]) == 0
    assert add([]) == 0


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        add(None)


def test_r1_elemento_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        add([1, "2"])


def test_r1_float_no_indice_impar_par_mod_funciona():
    # 2.0 % 2 == 0.0 -> considerado par, soma float
    assert add([0, 2.0]) == 2.0
