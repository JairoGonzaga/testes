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


def test_r1_linhas_vazias_e_linhas_com_tamanhos_diferentes():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_r1_valor_nao_encontrado_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_ocorrencia_unica():
    lst = [[5, 6], [7, 8]]
    assert get_row(lst, 8) == [(1, 1)]


def test_r1_ordenacao_crescente_por_linha():
    # Ocorrências em várias linhas devem aparecer em ordem crescente de linha
    lst = [[9], [9], [9]]
    assert get_row(lst, 9) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_decrescente_por_coluna_dentro_da_linha():
    # Dentro da mesma linha, colunas em ordem decrescente
    lst = [[2, 2, 2]]
    assert get_row(lst, 2) == [(0, 2), (0, 1), (0, 0)]


def test_r1_linhas_todas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_valor_em_todas_as_linhas_e_colunas_iguais():
    lst = [[0, 0], [0, 0]]
    assert get_row(lst, 0) == [(0, 1), (0, 0), (1, 1), (1, 0)]


def test_r1_valor_zero_e_negativo_sao_tratados_como_inteiros_comuns():
    lst = [[-1, 0], [0, -1]]
    assert get_row(lst, -1) == [(0, 0), (1, 1)]
    assert get_row(lst, 0) == [(0, 1), (1, 0)]
