import pytest
from alvo import sort_third


# R1 — Índices não divisíveis por 3 permanecem iguais; índices divisíveis por 3
# recebem os valores dos mesmos índices de l, ordenados entre si.

def test_r1_exemplo_docstring_sem_alteracao_relevante():
    # Índices 0, 3, 6 (divisíveis por 3) contêm 1, 2, 3 -> já ordenados.
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_com_reordenacao():
    # Índices divisíveis por 3: 0 (5), 3 (4), 6 (2) -> ordenados: 2, 4, 5
    # Índices restantes permanecem: 1->6, 2->3, 4->8, 5->9
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento():
    assert sort_third([7]) == [7]


def test_r1_dois_elementos_nao_sao_alterados_fora_do_indice_zero():
    # Apenas o índice 0 é divisível por 3; com um único índice, nada muda.
    assert sort_third([9, 4]) == [9, 4]


def test_r1_indices_nao_divisiveis_por_3_sao_preservados():
    entrada = [10, 20, 30, 40, 50, 60, 70, 80]
    saida = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert saida[i] == entrada[i], f"índice {i} deveria ser preservado"


def test_r1_indices_divisiveis_por_3_contem_mesmos_valores_ordenados():
    entrada = [8, 1, 7, 3, 9, 2, 6, 5, 4]
    # Índices 0, 3, 6: valores 8, 3, 6 -> ordenados: 3, 6, 8
    esperado = [3, 1, 7, 6, 9, 2, 8, 5, 4]
    assert sort_third(entrada) == esperado


def test_r1_indices_divisiveis_por_3_ordenados_em_ordem_crescente():
    entrada = [4, 0, 0, 2, 0, 0, 1]
    # Índices 0, 3, 6: valores 4, 2, 1 -> ordenados: 1, 2, 4
    esperado = [1, 0, 0, 2, 0, 0, 4]
    assert sort_third(entrada) == esperado


def test_r1_valores_repetidos_nos_indices_divisiveis_por_3():
    entrada = [3, 1, 2, 3, 1, 2, 3]
    # Índices 0, 3, 6: 3, 3, 3 -> permanecem 3, 3, 3
    assert sort_third(entrada) == [3, 1, 2, 3, 1, 2, 3]


def test_r1_valores_negativos_sao_ordenados_nos_indices_corretos():
    entrada = [-1, 5, 2, -7, 3, 4, 0]
    # Índices 0, 3, 6: -1, -7, 0 -> ordenados: -7, -1, 0
    esperado = [-7, 5, 2, -1, 3, 4, 0]
    assert sort_third(entrada) == esperado


def test_r1_nao_altera_a_lista_original():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_tamanho_da_saida_igual_ao_da_entrada():
    entrada = [1, 9, 4, 7, 2, 8, 3, 6, 5, 0]
    assert len(sort_third(entrada)) == len(entrada)


def test_r1_saida_tem_mesmos_elementos_que_a_entrada():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    assert sorted(sort_third(entrada)) == sorted(entrada)
