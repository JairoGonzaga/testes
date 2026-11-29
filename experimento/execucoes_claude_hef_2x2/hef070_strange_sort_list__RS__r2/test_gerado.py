import pytest
from alvo import strange_sort_list


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sequencia_crescente():
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_exemplo_docstring_todos_iguais():
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_exemplo_docstring_lista_vazia():
    assert strange_sort_list([]) == []


# ---------------------------------------------------------------------------
# R1 - Alternancia min/max (ramo switch=True e switch=False)
# ---------------------------------------------------------------------------

def test_r1_inicia_com_minimo_depois_maximo():
    # switch comeca True (min), depois False (max), depois True...
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_r1_alternancia_com_seis_elementos():
    assert strange_sort_list([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]


def test_r1_alternancia_com_cinco_elementos_termina_em_minimo():
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_lista_ordem_decrescente():
    assert strange_sort_list([4, 3, 2, 1]) == [1, 4, 2, 3]


def test_r1_lista_desordenada_mista():
    assert strange_sort_list([9, -2, 7, 0, 4]) == [-2, 9, 0, 7, 4]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho (laco while: 0, 1, 2 elementos)
# ---------------------------------------------------------------------------

def test_r1_um_elemento_retorna_o_proprio_elemento():
    assert strange_sort_list([42]) == [42]


def test_r1_dois_elementos_ordenados():
    assert strange_sort_list([1, 2]) == [1, 2]


def test_r1_dois_elementos_desordenados():
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_tres_elementos_limite_do_laco():
    assert strange_sort_list([2, 3, 1]) == [1, 3, 2]


# ---------------------------------------------------------------------------
# R1 - Duplicatas (remove(), min e max com valores repetidos)
# ---------------------------------------------------------------------------

def test_r1_duplicatas_parciais():
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_duplicatas_min_e_max_repetidos():
    assert strange_sort_list([1, 3, 3, 1]) == [1, 3, 1, 3]


def test_r1_todos_iguais_com_tamanho_impar():
    assert strange_sort_list([7, 7, 7]) == [7, 7, 7]


def test_r1_um_minimo_repetido_e_um_maximo_unico():
    assert strange_sort_list([0, 0, 9]) == [0, 9, 0]


# ---------------------------------------------------------------------------
# R1 - Valores negativos, zero e extremos
# ---------------------------------------------------------------------------

def test_r1_apenas_negativos():
    assert strange_sort_list([-1, -5, -3]) == [-5, -1, -3]


def test_r1_zero_no_meio_dos_valores():
    assert strange_sort_list([0, -1, 1]) == [-1, 1, 0]


def test_r1_inteiros_grandes():
    assert strange_sort_list([10**12, -10**12, 0]) == [-10**12, 10**12, 0]


# ---------------------------------------------------------------------------
# R1 - Comportamento de efeito colateral (lst e modificada in-place)
# ---------------------------------------------------------------------------

def test_r1_entrada_e_consumida_in_place():
    entrada = [1, 2, 3, 4]
    strange_sort_list(entrada)
    assert entrada == []


def test_r1_retorno_e_nova_lista_distinta_da_entrada():
    entrada = [3, 1, 2]
    resultado = strange_sort_list(entrada)
    assert resultado is not entrada


def test_r1_lista_vazia_nao_altera_entrada():
    entrada = []
    assert strange_sort_list(entrada) == []
    assert entrada == []


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual: erro vindo de min/max/remove)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list(None)


def test_r1_lista_com_tipos_misturados_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list([1, "a", 2])


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list(5)
