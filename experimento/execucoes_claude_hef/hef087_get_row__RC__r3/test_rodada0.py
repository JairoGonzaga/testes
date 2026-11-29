import pytest
from alvo import get_row


# R1 — Retorna coordenadas (linha, coluna) onde o valor é igual a x,
# ordenadas por linha crescente e, dentro de cada linha, por coluna decrescente.


def test_r1_exemplo_da_docstring_primeiro():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_row([], 1) == []


def test_r1_linhas_vazias_e_valor_unico():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_todas_linhas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_lista_com_uma_linha_vazia_apenas():
    assert get_row([[]], 1) == []


def test_r1_uma_unica_linha_ordena_colunas_decrescente():
    assert get_row([[1, 1, 1]], 1) == [(0, 2), (0, 1), (0, 0)]


def test_r1_uma_unica_celula_que_corresponde():
    assert get_row([[5]], 5) == [(0, 0)]


def test_r1_uma_unica_celula_que_nao_corresponde():
    assert get_row([[5]], 4) == []


def test_r1_ordenacao_por_linha_crescente_entre_linhas():
    lst = [[7], [7], [7]]
    assert get_row(lst, 7) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_colunas_decrescente_dentro_da_linha():
    lst = [[0, 1, 0, 1, 0, 1]]
    assert get_row(lst, 1) == [(0, 5), (0, 3), (0, 1)]


def test_r1_ordenacao_combinada_linhas_crescente_colunas_decrescente():
    lst = [
        [2, 0, 2],
        [0, 2],
        [2, 2, 2],
    ]
    assert get_row(lst, 2) == [
        (0, 2),
        (0, 0),
        (1, 1),
        (2, 2),
        (2, 1),
        (2, 0),
    ]


def test_r1_valor_zero_como_alvo():
    lst = [[0, 1], [1, 0]]
    assert get_row(lst, 0) == [(0, 0), (1, 1)]


def test_r1_valor_negativo_como_alvo():
    lst = [[-1, 0], [-1, -1]]
    assert get_row(lst, -1) == [(0, 0), (1, 1), (1, 0)]


def test_r1_valor_negativo_ausente():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, -1) == []


def test_r1_tipos_diferentes_nao_sao_iguais_string_vs_inteiro():
    lst = [["1", 1]]
    assert get_row(lst, 1) == [(0, 1)]


def test_r1_float_igual_a_inteiro_e_considerado_igual():
    lst = [[1.0, 2]]
    assert get_row(lst, 1) == [(0, 0)]


def test_r1_none_como_alvo():
    lst = [[None, 1], [None]]
    assert get_row(lst, None) == [(0, 0), (1, 0)]


def test_r1_string_como_alvo():
    lst = [["a", "b"], ["a"]]
    assert get_row(lst, "a") == [(0, 0), (1, 0)]


def test_r1_linhas_de_tamanhos_diferentes():
    lst = [[1], [1, 1], [1, 1, 1, 1]]
    assert get_row(lst, 1) == [
        (0, 0),
        (1, 1),
        (1, 0),
        (2, 3),
        (2, 2),
        (2, 1),
        (2, 0),
    ]


def test_r1_primeira_e_ultima_celula_da_matriz():
    lst = [[9, 0], [0, 9]]
    assert get_row(lst, 9) == [(0, 0), (1, 1)]


def test_r1_valor_em_todas_as_celulas():
    lst = [[3, 3], [3]]
    assert get_row(lst, 3) == [(0, 1), (0, 0), (1, 0)]


def test_r1_nao_modifica_a_entrada():
    lst = [[1, 2, 1], [1]]
    copia = [list(linha) for linha in lst]
    get_row(lst, 1)
    assert lst == copia


def test_r1_resultado_e_lista_de_tuplas():
    resultado = get_row([[1]], 1)
    assert isinstance(resultado, list)
    assert all(isinstance(c, tuple) and len(c) == 2 for c in resultado)


def test_r1_indices_comecam_em_zero():
    lst = [[5]]
    resultado = get_row(lst, 5)
    assert resultado[0] == (0, 0)




def test_r1_linha_nao_iteravel_levanta_excecao():
    with pytest.raises(TypeError):
        get_row([5], 1)
