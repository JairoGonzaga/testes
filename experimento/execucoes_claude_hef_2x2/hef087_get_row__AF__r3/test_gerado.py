import pytest
from alvo import get_row


# R1 — Encontrar as coordenadas (linha, coluna) de todas as ocorrências de x,
# ordenadas por linha crescente e, dentro de cada linha, por coluna decrescente.

def test_r1_exemplo_principal_docstring():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_row([], 1) == []


def test_r1_linhas_vazias_e_ocorrencia_unica():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_todas_as_linhas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_ordenacao_por_linha_crescente():
    lst = [
        [5],
        [5],
        [5],
    ]
    result = get_row(lst, 5)
    rows = [r for r, _ in result]
    assert rows == sorted(rows)
    assert result == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_por_coluna_decrescente_dentro_da_linha():
    lst = [[7, 0, 7, 0, 7]]
    assert get_row(lst, 7) == [(0, 4), (0, 2), (0, 0)]


def test_r1_uma_unica_linha_com_uma_ocorrencia():
    assert get_row([[4, 9, 4]], 9) == [(0, 1)]


def test_r1_coordenadas_sao_tuplas_de_linha_e_coluna_base_zero():
    result = get_row([[0, 1], [1, 0]], 1)
    assert all(isinstance(c, tuple) and len(c) == 2 for c in result)
    assert result == [(0, 1), (1, 0)]


def test_r1_valor_na_primeira_posicao_da_ultima_linha():
    lst = [[2, 2], [2], [1, 2, 3, 4, 5]]
    assert get_row(lst, 1) == [(2, 0)]
