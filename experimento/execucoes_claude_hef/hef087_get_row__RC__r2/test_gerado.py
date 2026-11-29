import pytest
from alvo import get_row


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_matriz_irregular_x1():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_row([], 1) == []


def test_r1_linhas_vazias_e_valor_na_ultima_posicao():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


# ---------------------------------------------------------------------------
# R1 - Ordenação: linhas ascendentes, colunas descendentes dentro da linha
# ---------------------------------------------------------------------------

def test_r1_ordenacao_linhas_ascendente_colunas_descendente():
    lst = [
        [7, 0, 7],
        [7],
        [0, 7, 7, 7],
    ]
    assert get_row(lst, 7) == [(0, 2), (0, 0), (1, 0), (2, 3), (2, 2), (2, 1)]


def test_r1_ordenacao_colunas_descendente_mesma_linha():
    lst = [[5, 5, 5, 5]]
    assert get_row(lst, 5) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_ordenacao_linhas_ascendente_entre_linhas():
    lst = [
        [9],
        [9],
        [9],
    ]
    assert get_row(lst, 9) == [(0, 0), (1, 0), (2, 0)]


# ---------------------------------------------------------------------------
# R1 - Casos sem ocorrência e valores-limite de x
# ---------------------------------------------------------------------------

def test_r1_valor_inexistente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_lista_somente_com_linhas_vazias_retorna_vazio():
    assert get_row([[], [], []], 1) == []


def test_r1_x_zero_encontrado():
    lst = [[0, 1], [2, 0]]
    assert get_row(lst, 0) == [(0, 0), (1, 1)]


def test_r1_x_negativo_encontrado():
    lst = [[-1, 2], [-1]]
    assert get_row(lst, -1) == [(0, 0), (1, 0)]


def test_r1_x_negativo_inexistente():
    lst = [[1, 2], [3]]
    assert get_row(lst, -1) == []


# ---------------------------------------------------------------------------
# R1 - Limites de tipo e entradas atípicas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_valor_flutuante_igual_a_inteiro_casa():
    # Comparação com == : 1.0 == 1 é True
    lst = [[1.0, 2], [1]]
    assert get_row(lst, 1) == [(0, 0), (1, 0)]


def test_r1_string_nao_casa_com_inteiro():
    lst = [["1", 1]]
    assert get_row(lst, 1) == [(0, 1)]


def test_r1_booleano_true_casa_com_1():
    # True == 1 em Python
    lst = [[True, 1, False]]
    assert get_row(lst, 1) == [(0, 1), (0, 0)]


def test_r1_none_nao_casa_com_x_inteiro():
    lst = [[None, 1]]
    assert get_row(lst, 1) == [(0, 1)]


def test_r1_x_none_encontra_nones():
    lst = [[None, 1], [None]]
    assert get_row(lst, None) == [(0, 0), (1, 0)]


def test_r1_sublistas_com_tamanhos_diferentes():
    lst = [[4], [4, 4], [], [4, 4, 4]]
    assert get_row(lst, 4) == [(0, 0), (1, 1), (1, 0), (3, 2), (3, 1), (3, 0)]


def test_r1_lista_de_uma_linha_com_uma_ocorrencia():
    assert get_row([[3]], 3) == [(0, 0)]


def test_r1_nao_modifica_entrada():
    lst = [[1, 2], [1]]
    copia = [list(l) for l in lst]
    get_row(lst, 1)
    assert lst == copia
