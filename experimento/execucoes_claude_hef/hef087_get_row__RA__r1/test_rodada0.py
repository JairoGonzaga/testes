import pytest
from alvo import get_row


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_matriz_irregular_valor_1():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_exemplo_lista_vazia():
    assert get_row([], 1) == []


def test_r1_exemplo_linha_vazia_e_linhas_de_tamanhos_diferentes():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


# ---------------------------------------------------------------------------
# R1 - Ordenação: linhas ascendentes, colunas descendentes dentro da linha
# ---------------------------------------------------------------------------

def test_r1_ordenacao_linhas_ascendentes():
    lst = [[7], [7], [7]]
    assert get_row(lst, 7) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_colunas_descendentes_na_mesma_linha():
    lst = [[5, 5, 5, 5]]
    assert get_row(lst, 5) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_ordenacao_combinada_linhas_e_colunas():
    lst = [
        [0, 9, 9],
        [9, 0, 9],
    ]
    assert get_row(lst, 9) == [(0, 2), (0, 1), (1, 2), (1, 0)]


# ---------------------------------------------------------------------------
# R1 - Casos sem ocorrência e entradas degeneradas
# ---------------------------------------------------------------------------

def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_apenas_linhas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_lista_vazia_com_x_zero():
    assert get_row([], 0) == []


def test_r1_uma_unica_linha_uma_unica_ocorrencia():
    assert get_row([[4]], 4) == [(0, 0)]


def test_r1_uma_unica_linha_sem_ocorrencia():
    assert get_row([[4]], 5) == []


# ---------------------------------------------------------------------------
# R1 - Valores-limite e tipos de x
# ---------------------------------------------------------------------------

def test_r1_x_zero_encontrado():
    lst = [[0, 1], [2, 0]]
    assert get_row(lst, 0) == [(0, 0), (1, 1)]


def test_r1_x_negativo_encontrado():
    lst = [[-1, 2], [3, -1]]
    assert get_row(lst, -1) == [(0, 0), (1, 1)]


def test_r1_x_negativo_ausente():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, -1) == []


def test_r1_comparacao_por_igualdade_nao_por_identidade_de_bool():
    # True == 1 em Python: o código compara com ==, então 1 casa com True.
    lst = [[True, 1, 0]]
    assert get_row(lst, 1) == [(0, 1), (0, 0)]


def test_r1_x_float_igual_a_inteiro_casa():
    lst = [[1, 2.0, 3]]
    assert get_row(lst, 2) == [(0, 1)]


def test_r1_x_string_sem_correspondencia_numerica():
    lst = [[1, 2, 3]]
    assert get_row(lst, "1") == []


def test_r1_elementos_string_e_x_string():
    lst = [["a", "b"], ["a"]]
    assert get_row(lst, "a") == [(0, 0), (1, 0)]


def test_r1_x_none_casa_com_none_na_matriz():
    lst = [[None, 1], [2, None]]
    assert get_row(lst, None) == [(0, 0), (1, 1)]


# ---------------------------------------------------------------------------
# R1 - Estruturas de entrada não regulares e tuplas
# ---------------------------------------------------------------------------

def test_r1_linhas_de_tamanhos_muito_diferentes():
    lst = [[1], [], [1, 1, 1, 1], [2, 1]]
    assert get_row(lst, 1) == [(0, 0), (2, 3), (2, 2), (2, 1), (2, 0), (3, 1)]


def test_r1_linhas_podem_ser_tuplas():
    lst = [(1, 2), (2, 1)]
    assert get_row(lst, 1) == [(0, 0), (1, 1)]


def test_r1_nao_modifica_entrada():
    lst = [[1, 2], [1]]
    copia = [list(linha) for linha in lst]
    get_row(lst, 1)
    assert lst == copia


def test_r1_retorna_lista_de_tuplas():
    resultado = get_row([[1, 1]], 1)
    assert isinstance(resultado, list)
    assert all(isinstance(t, tuple) and len(t) == 2 for t in resultado)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: exceção ou não tratado)
# ---------------------------------------------------------------------------

def test_r1_lst_none_levanta_typeerror():
    with pytest.raises(TypeError):
        get_row(None, 1)


def test_r1_lst_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        get_row(5, 1)


def test_r1_linha_nao_sequencia_levanta_typeerror():
    # len() sobre int dentro do comprehension
    with pytest.raises(TypeError):
        get_row([1, 2], 1)


def test_r1_elementos_nao_comparaveis_na_ordenacao_nao_ocorrem():
    # A ordenação usa apenas índices inteiros, logo nunca compara x com outros tipos.
    lst = [[{"a": 1}, 1]]
    assert get_row(lst, 1) == [(0, 1)]
