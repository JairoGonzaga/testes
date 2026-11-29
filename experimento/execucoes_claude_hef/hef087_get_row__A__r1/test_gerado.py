import pytest
from alvo import get_row


# R1 — Encontrar as coordenadas (linha, coluna) de todas as ocorrências de x,
# ordenadas por linha crescente e, dentro de cada linha, por coluna decrescente.

def test_r1_exemplo_principal_da_docstring():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_row([], 1) == []


def test_r1_linhas_vazias_e_colunas_irregulares():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_ordena_linhas_em_ordem_crescente():
    lst = [
        [7],
        [7],
        [7],
    ]
    resultado = get_row(lst, 7)
    assert [r for r, _ in resultado] == sorted(r for r, _ in resultado)


def test_r1_colunas_dentro_da_linha_em_ordem_decrescente():
    lst = [[5, 5, 5, 5]]
    assert get_row(lst, 5) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_coordenadas_sao_tuplas_row_col_baseadas_em_zero():
    lst = [[0, 9], [9, 0]]
    resultado = get_row(lst, 9)
    assert all(isinstance(t, tuple) and len(t) == 2 for t in resultado)
    assert resultado == [(0, 1), (1, 0)]


def test_r1_lista_de_linhas_todas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_valor_em_unica_linha_unica_coluna():
    assert get_row([[4]], 4) == [(0, 0)]


def test_r1_ocorrencias_em_multiplas_linhas_com_colunas_diferentes():
    lst = [
        [2, 1],
        [1],
        [0, 0, 1],
    ]
    assert get_row(lst, 1) == [(0, 1), (0, 0), (1, 0), (2, 2)]
