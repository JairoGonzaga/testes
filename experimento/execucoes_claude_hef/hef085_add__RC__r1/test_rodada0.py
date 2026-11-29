import pytest
from alvo import add


# R1: soma os elementos pares que estão em índices ímpares.

def test_r1_exemplo_da_docstring():
    # Índice 1 = 2 (par, soma), índice 3 = 7 (ímpar, ignorado)
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_com_um_elemento_retorna_zero():
    # range(1, 1, 2) é vazio: nenhum índice ímpar existe
    assert add([5]) == 0


def test_r1_lista_com_dois_elementos_par_no_indice_1():
    assert add([1, 4]) == 4


def test_r1_lista_com_dois_elementos_impar_no_indice_1():
    assert add([4, 3]) == 0


def test_r1_somente_indices_pares_nao_sao_somados():
    # elementos pares em índices pares (0, 2, 4) são ignorados
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_elementos_pares_em_todos_os_indices_impares():
    # índices 1, 3, 5 com valores pares
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_r1_elementos_impares_em_todos_os_indices_impares():
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_r1_mistura_de_pares_e_impares_em_indices_impares():
    # índice 1 = 2 (soma), índice 3 = 5 (ignora), índice 5 = 8 (soma)
    assert add([9, 2, 9, 5, 9, 8]) == 10


def test_r1_zero_em_indice_impar_e_considerado_par():
    # 0 % 2 == 0, portanto entra na soma
    assert add([1, 0]) == 0
    assert add([1, 0, 1, 6]) == 6


def test_r1_valor_par_negativo_em_indice_impar_e_somado():
    # -4 % 2 == 0 em Python
    assert add([1, -4]) == -4


def test_r1_valor_impar_negativo_em_indice_impar_e_ignorado():
    # -3 % 2 == 1 em Python
    assert add([1, -3]) == 0


def test_r1_mistura_de_negativos_e_positivos_pares():
    # índice 1 = -2 (soma), índice 3 = 4 (soma), índice 5 = -5 (ignora)
    assert add([0, -2, 0, 4, 0, -5]) == 2


def test_r1_lista_com_tamanho_impar_ultimo_indice_par_ignorado():
    # tamanho 5: índices ímpares 1 e 3; índice 4 (par) não entra
    assert add([0, 2, 0, 4, 6]) == 6


def test_r1_lista_com_tamanho_par_ultimo_indice_impar_considerado():
    # tamanho 4: índice ímpar 3 é o último
    assert add([0, 2, 0, 8]) == 10


def test_r1_valores_grandes():
    assert add([0, 10**12, 0, 2 * 10**12]) == 3 * 10**12


def test_r1_lista_vazia_retorna_zero():
    # Embora a docstring diga "não vazia", o código atual retorna 0
    assert add([]) == 0


def test_r1_lista_nao_modificada_pelo_metodo():
    lst = [4, 2, 6, 7]
    add(lst)
    assert lst == [4, 2, 6, 7]


def test_r1_entrada_com_tipo_nao_inteiro_levanta_erro():
    # Entradas fora da especificação (não inteiras) não são tratadas pelo código
    with pytest.raises(TypeError):
        add([0, "2"])


def test_r1_entrada_nao_lista_levanta_erro():
    with pytest.raises(TypeError):
        add(None)
