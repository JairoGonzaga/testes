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


def test_r1_exemplo_linhas_vazias_e_irregulares():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


# ---------------------------------------------------------------------------
# R1 - Ordenação: linhas ascendentes, colunas descendentes dentro da linha
# ---------------------------------------------------------------------------

def test_r1_ordenacao_linhas_ascendentes():
    lst = [[5], [5], [5]]
    assert get_row(lst, 5) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_colunas_descendentes_na_mesma_linha():
    lst = [[1, 1, 1, 1]]
    assert get_row(lst, 1) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_ordenacao_combinada_linhas_e_colunas():
    lst = [
        [0, 7, 7],
        [7, 0, 7],
    ]
    assert get_row(lst, 7) == [(0, 2), (0, 1), (1, 2), (1, 0)]


# ---------------------------------------------------------------------------
# R1 - Caminhos de entrada: sem ocorrências, lista vazia, linhas vazias
# ---------------------------------------------------------------------------

def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_lista_de_listas_vazias_retorna_vazio():
    assert get_row([[], [], []], 1) == []


def test_r1_lista_externa_vazia_com_x_zero():
    assert get_row([], 0) == []


def test_r1_linha_vazia_no_meio_nao_quebra_indices():
    lst = [[2], [], [2]]
    assert get_row(lst, 2) == [(0, 0), (2, 0)]


# ---------------------------------------------------------------------------
# R1 - Comparação de igualdade: somente valores iguais a x são capturados
# ---------------------------------------------------------------------------

def test_r1_captura_apenas_valores_iguais_a_x_limite_inferior():
    lst = [[0, 1, 2]]
    assert get_row(lst, 0) == [(0, 0)]


def test_r1_captura_apenas_valores_iguais_a_x_limite_superior():
    lst = [[0, 1, 2]]
    assert get_row(lst, 2) == [(0, 2)]


def test_r1_nao_captura_vizinhos_de_x():
    lst = [[1, 2, 3]]
    assert get_row(lst, 2) == [(0, 1)]


def test_r1_valor_x_zero_capturado_corretamente():
    lst = [[0, 1, 0], [0]]
    assert get_row(lst, 0) == [(0, 2), (0, 0), (1, 0)]


# ---------------------------------------------------------------------------
# R1 - Tipos de valores: comparação usa igualdade Python (==)
# ---------------------------------------------------------------------------

def test_r1_negativos_sao_comparados_normalmente():
    lst = [[-1, 1, -1]]
    assert get_row(lst, -1) == [(0, 2), (0, 0)]


def test_r1_float_igual_a_inteiro_e_capturado():
    lst = [[1.0, 2, 1]]
    assert get_row(lst, 1) == [(0, 2), (0, 0)]


def test_r1_string_nao_e_igual_a_inteiro():
    lst = [["1", 1]]
    assert get_row(lst, 1) == [(0, 1)]


def test_r1_none_nao_e_capturado_por_inteiro():
    lst = [[None, 1]]
    assert get_row(lst, 1) == [(0, 1)]


# ---------------------------------------------------------------------------
# R1 - Entradas com elementos não-listas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_lista_externa_none_levanta_typeerror():
    with pytest.raises(TypeError):
        get_row(None, 1)


def test_r1_entrada_invalida_linha_nao_sequencia_levanta_typeerror():
    with pytest.raises(TypeError):
        get_row([5], 5)


def test_r1_linha_como_string_indexa_caracteres():
    # Strings são sequências: cada caractere é comparado com x
    lst = ["ab", "ba"]
    assert get_row(lst, "a") == [(0, 0), (1, 1)]


# ---------------------------------------------------------------------------
# R1 - Grandes dimensões e repetições
# ---------------------------------------------------------------------------

def test_r1_muitas_ocorrencias_mesma_linha():
    lst = [[3] * 5]
    assert get_row(lst, 3) == [(0, 4), (0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_muitas_linhas_com_uma_ocorrencia_cada():
    lst = [[1], [2, 1], [3, 4, 1]]
    assert get_row(lst, 1) == [(0, 0), (1, 1), (2, 2)]


def test_r1_matriz_sem_ocorrencias_em_linhas_intermediarias():
    lst = [[1], [2], [1]]
    assert get_row(lst, 1) == [(0, 0), (2, 0)]
