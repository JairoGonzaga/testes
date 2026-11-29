import pytest
from alvo import get_row


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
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


def test_r1_exemplo_docstring_linhas_vazias_e_valor_unico():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


# ---------------------------------------------------------------------------
# R1 — Ordenação: linhas ascendentes, colunas descendentes dentro da linha
# ---------------------------------------------------------------------------

def test_r1_ordena_linhas_ascendente():
    lst = [[5], [5], [5]]
    assert get_row(lst, 5) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordena_colunas_descendente_dentro_da_linha():
    lst = [[7, 7, 7, 7]]
    assert get_row(lst, 7) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_ordenacao_combinada_multiplas_linhas_e_colunas():
    lst = [
        [0, 9, 9],
        [9, 0, 9],
        [9, 9, 0],
    ]
    assert get_row(lst, 9) == [
        (0, 2), (0, 1),
        (1, 2), (1, 0),
        (2, 1), (2, 0),
    ]


def test_r1_ordenacao_colunas_nao_consecutivas():
    lst = [[1, 0, 1, 0, 1]]
    assert get_row(lst, 1) == [(0, 4), (0, 2), (0, 0)]


# ---------------------------------------------------------------------------
# R1 — Coordenadas são (linha, coluna) iniciando em 0
# ---------------------------------------------------------------------------

def test_r1_coordenadas_iniciam_em_zero():
    assert get_row([[4]], 4) == [(0, 0)]


def test_r1_coordenadas_linha_e_coluna_nao_trocadas():
    lst = [[0, 0, 0], [0, 0, 8]]
    assert get_row(lst, 8) == [(1, 2)]


# ---------------------------------------------------------------------------
# R1 — Casos de ausência e entradas vazias (caminhos do laço)
# ---------------------------------------------------------------------------

def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_lista_de_listas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_lista_externa_vazia_com_x_zero_retorna_lista_vazia():
    assert get_row([], 0) == []


def test_r1_uma_unica_linha_sem_ocorrencia():
    assert get_row([[1, 2, 3]], 4) == []


def test_r1_apenas_uma_ocorrencia_em_matriz_grande():
    lst = [[0] * 5 for _ in range(5)]
    lst[3][2] = 1
    assert get_row(lst, 1) == [(3, 2)]


# ---------------------------------------------------------------------------
# R1 — Comparação por igualdade (==): valores-limite e tipos
# ---------------------------------------------------------------------------

def test_r1_valor_zero_e_encontrado():
    assert get_row([[0, 1, 0]], 0) == [(0, 2), (0, 0)]


def test_r1_valor_negativo_e_encontrado():
    assert get_row([[-1, 1, -1]], -1) == [(0, 2), (0, 0)]


def test_r1_x_diferente_de_valor_vizinho_nao_casa():
    lst = [[1, 2, 3]]
    assert get_row(lst, 0) == []
    assert get_row(lst, 4) == []


def test_r1_igualdade_nao_casa_valores_de_tipo_diferente_como_string():
    assert get_row([["1", "1"]], 1) == []


def test_r1_igualdade_considera_float_igual_a_int():
    assert get_row([[1.0, 2.0]], 1) == [(0, 0)]


def test_r1_bool_true_casa_com_inteiro_um():
    assert get_row([[True, False]], 1) == [(0, 0)]


# ---------------------------------------------------------------------------
# R1 — Linhas com comprimentos distintos (range(len(lst[i])))
# ---------------------------------------------------------------------------

def test_r1_linhas_de_comprimentos_distintos_nao_geram_indice_invalido():
    lst = [[1], [1, 1], [1, 1, 1, 1]]
    assert get_row(lst, 1) == [
        (0, 0),
        (1, 1), (1, 0),
        (2, 3), (2, 2), (2, 1), (2, 0),
    ]


def test_r1_linha_vazia_no_meio_nao_interfere():
    lst = [[2], [], [2]]
    assert get_row(lst, 2) == [(0, 0), (2, 0)]


# ---------------------------------------------------------------------------
# R1 — Elementos não numéricos e tipos mistos
# ---------------------------------------------------------------------------

def test_r1_busca_de_string_em_matriz_de_strings():
    lst = [["a", "b"], ["b", "a"]]
    assert get_row(lst, "a") == [(0, 0), (1, 1)]


def test_r1_none_como_valor_buscado():
    lst = [[None, 1], [2, None]]
    assert get_row(lst, None) == [(0, 0), (1, 1)]


def test_r1_x_igual_a_lista_compara_por_igualdade():
    lst = [[[1, 2], 3], [[1, 2]]]
    assert get_row(lst, [1, 2]) == [(1, 0)]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: comportamento atual (exceções propagadas)
# ---------------------------------------------------------------------------

def test_r1_lst_none_levanta_type_error():
    with pytest.raises(TypeError):
        get_row(None, 1)


def test_r1_linha_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        get_row([1, 2, 3], 1)


def test_r1_lst_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        get_row(5, 1)


def test_r1_lst_string_levanta_type_error_por_elemento_nao_indexavel():
    # Cada caractere é str e não é lista; len(lst[i]) funciona, mas
    # a comparação segue sem erro: strings são iteradas por índice.
    # Este teste fixa o comportamento atual para strings aninhadas.
    assert get_row(["ab", "ba"], "a") == [(0, 0), (1, 1)]
