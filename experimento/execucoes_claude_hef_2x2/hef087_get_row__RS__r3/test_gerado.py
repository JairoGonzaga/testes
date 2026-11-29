import pytest
from alvo import get_row


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_matriz_irregular():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_exemplo_docstring_lista_vazia():
    assert get_row([], 1) == []


def test_r1_exemplo_docstring_linhas_vazias_e_colunas_variaveis():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


# ---------------------------------------------------------------------------
# R1 - Ordenação: linhas ascendentes, colunas descendentes dentro da linha
# ---------------------------------------------------------------------------

def test_r1_ordenacao_linhas_ascendente():
    lst = [[7], [7], [7]]
    assert get_row(lst, 7) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_colunas_descendente_na_mesma_linha():
    lst = [[5, 5, 5, 5]]
    assert get_row(lst, 5) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_ordenacao_combinada_linhas_e_colunas():
    lst = [
        [0, 9, 9],
        [9, 0, 9],
    ]
    assert get_row(lst, 9) == [(0, 2), (0, 1), (1, 2), (1, 0)]


# ---------------------------------------------------------------------------
# R1 - Casos de não ocorrência e listas vazias (caminho sem resultados)
# ---------------------------------------------------------------------------

def test_r1_valor_nao_encontrado_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_lista_de_listas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_lista_vazia_com_qualquer_x_retorna_lista_vazia():
    assert get_row([], 0) == []


# ---------------------------------------------------------------------------
# R1 - Ocorrência única e múltiplas ocorrências
# ---------------------------------------------------------------------------

def test_r1_ocorrencia_unica():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 4) == [(1, 1)]


def test_r1_multiplas_ocorrencias_na_mesma_linha():
    lst = [[2, 1, 2, 1, 2]]
    assert get_row(lst, 2) == [(0, 4), (0, 2), (0, 0)]


def test_r1_ocorrencias_em_todas_as_linhas():
    lst = [[1, 1], [1, 1], [1, 1]]
    assert get_row(lst, 1) == [
        (0, 1), (0, 0),
        (1, 1), (1, 0),
        (2, 1), (2, 0),
    ]


# ---------------------------------------------------------------------------
# Valores-limite do alvo (x) e dos elementos
# ---------------------------------------------------------------------------

def test_r1_x_zero_encontrado():
    lst = [[0, 1], [2, 0]]
    assert get_row(lst, 0) == [(1, 1), (0, 0)]


def test_r1_x_negativo_encontrado():
    lst = [[-1, 0], [1, -1]]
    assert get_row(lst, -1) == [(1, 1), (0, 0)]


def test_r1_x_nao_confunde_com_zero_ou_um_adjacentes():
    lst = [[0, 1, 2]]
    assert get_row(lst, 2) == [(0, 2)]
    assert get_row(lst, 1) == [(0, 1)]
    assert get_row(lst, 0) == [(0, 0)]


def test_r1_x_inexistente_com_valores_proximos():
    lst = [[1, 3], [5, 7]]
    assert get_row(lst, 2) == []
    assert get_row(lst, 4) == []
    assert get_row(lst, 6) == []


# ---------------------------------------------------------------------------
# R1 - Tipos de elementos: comparação por igualdade (==)
# ---------------------------------------------------------------------------

def test_r1_comparacao_por_igualdade_int_e_float():
    lst = [[1.0, 2], [3, 1]]
    assert get_row(lst, 1) == [(1, 1), (0, 0)]


def test_r1_string_nao_iguala_inteiro():
    lst = [["1", 1]]
    assert get_row(lst, 1) == [(0, 1)]


def test_r1_none_como_elemento():
    lst = [[None, 1], [None]]
    assert get_row(lst, None) == [(1, 0), (0, 0)]


# ---------------------------------------------------------------------------
# R1 - Estrutura irregular: linhas de tamanhos diferentes
# ---------------------------------------------------------------------------

def test_r1_linhas_de_tamanhos_diferentes():
    lst = [[1], [1, 1, 1], [], [1, 1]]
    assert get_row(lst, 1) == [
        (0, 0),
        (1, 2), (1, 1), (1, 0),
        (3, 1), (3, 0),
    ]


def test_r1_apenas_ultima_linha_contem_valor():
    lst = [[], [], [4, 4]]
    assert get_row(lst, 4) == [(2, 1), (2, 0)]


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: exceções propagadas)
# ---------------------------------------------------------------------------

def test_r1_lst_none_levanta_type_error():
    with pytest.raises(TypeError):
        get_row(None, 1)


def test_r1_lst_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        get_row(5, 1)


def test_r1_linha_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        get_row([1, 2], 1)


def test_r1_linha_none_levanta_type_error():
    with pytest.raises(TypeError):
        get_row([None], 1)


# ---------------------------------------------------------------------------
# R1 - Imutabilidade da entrada (a função não deve alterar lst)
# ---------------------------------------------------------------------------

def test_r1_nao_altera_lista_de_entrada():
    lst = [[1, 2], [2, 1]]
    copia = [linha[:] for linha in lst]
    get_row(lst, 1)
    assert lst == copia


# ---------------------------------------------------------------------------
# R1 - Retorno é lista de tuplas (formato)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_de_tuplas_de_dois_inteiros():
    resultado = get_row([[1, 1]], 1)
    assert isinstance(resultado, list)
    assert all(isinstance(c, tuple) and len(c) == 2 for c in resultado)
    assert all(isinstance(i, int) and isinstance(j, int) for i, j in resultado)
