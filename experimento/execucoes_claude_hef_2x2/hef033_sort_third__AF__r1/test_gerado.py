import pytest
from alvo import sort_third


# R1 — Índices não divisíveis por 3 permanecem iguais; índices divisíveis por 3
# recebem, em ordem crescente, os valores dos índices divisíveis por 3 de l.


def test_r1_exemplo_da_docstring_sem_reordenacao():
    # Todos os valores nos índices 0, 3, 6 já estão em ordem; nada muda.
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_da_docstring_com_reordenacao():
    # Índices 0, 3, 6 contêm [5, 4, 2] -> ordenados [2, 4, 5].
    # Índices 1, 2, 4, 5 permanecem: 6, 3, 8, 9.
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento():
    assert sort_third([7]) == [7]


def test_r1_dois_elementos_nao_sao_alterados_fora_do_indice_zero():
    # Apenas o índice 0 é divisível por 3 nesta lista; o valor é o próprio.
    assert sort_third([9, 1]) == [9, 1]


def test_r1_indices_nao_divisiveis_por_3_sao_preservados():
    entrada = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    saida = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert saida[i] == entrada[i], f"índice {i} deveria ser preservado"


def test_r1_indices_divisiveis_por_3_contem_mesmos_valores_ordenados():
    entrada = [9, 1, 8, 7, 2, 6, 5, 3, 4]
    saida = sort_third(entrada)
    indices = [0, 3, 6]
    valores_originais = sorted(entrada[i] for i in indices)
    assert [saida[i] for i in indices] == valores_originais


def test_r1_indices_divisiveis_por_3_ficam_em_ordem_crescente():
    entrada = [9, 1, 8, 7, 2, 6, 5, 3, 4]
    saida = sort_third(entrada)
    atribuidos = [saida[i] for i in range(0, len(saida), 3)]
    assert atribuidos == sorted(atribuidos)


def test_r1_valores_repetidos_nos_indices_divisiveis_por_3():
    entrada = [3, 1, 2, 3, 5, 4, 3]
    # Índices 0, 3, 6 -> [3, 3, 3]; já ordenados.
    assert sort_third(entrada) == [3, 1, 2, 3, 5, 4, 3]


def test_r1_valores_negativos_e_zero():
    entrada = [0, -1, -5, -2, 4, 4, 1, 0, 9]
    # Índices 0, 3, 6 -> [0, -2, 1] -> ordenados [-2, 0, 1].
    # Índices 1, 2, 4, 5, 7, 8 permanecem.
    assert sort_third(entrada) == [-2, -1, -5, 0, 4, 4, 1, 0, 9]


def test_r1_lista_com_mesmo_tamanho_da_entrada():
    entrada = [4, 3, 2, 1, 0, -1, -2]
    assert len(sort_third(entrada)) == len(entrada)


def test_r1_nao_modifica_a_lista_de_entrada_se_nao_for_especificado():
    # Os dados de entrada não são descritos como alteráveis; verifica-se apenas
    # que o resultado é correto. Usamos cópia para comparação segura.
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia
