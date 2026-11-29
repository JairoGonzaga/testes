import pytest
from alvo import sort_third


# R1 — Índices não divisíveis por 3 permanecem idênticos;
#       índices divisíveis por 3 recebem os valores de seus índices, ordenados.

def test_r1_exemplo_docstring_sem_alteracao():
    # Exemplo da docstring: [1, 2, 3] -> [1, 2, 3]
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_com_reordenacao():
    # Exemplo da docstring: índices 0, 3, 6 -> valores [5, 4, 2] ordenados -> [2, 4, 5]
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_indices_nao_divisiveis_por_tres_sao_preservados():
    entrada = [9, 7, 8, 1, 2, 3]
    saida = sort_third(entrada)
    # índices 1, 2, 4, 5 (não divisíveis por 3) devem ser idênticos
    for i in (1, 2, 4, 5):
        assert saida[i] == entrada[i]


def test_r1_indices_divisiveis_por_tres_sao_ordenados():
    entrada = [9, 7, 8, 1, 2, 3]
    saida = sort_third(entrada)
    # índices 0, 3 contêm valores [9, 1] -> ordenados [1, 9]
    assert saida[0] == 1
    assert saida[3] == 9


def test_r1_valores_divisiveis_por_tres_sao_permutacao_dos_originais():
    entrada = [4, 1, 7, 3, 9, 2, 8, 5]
    saida = sort_third(entrada)
    originais = [entrada[i] for i in range(0, len(entrada), 3)]
    resultado = [saida[i] for i in range(0, len(saida), 3)]
    assert sorted(originais) == resultado


def test_r1_tamanho_da_lista_e_preservado():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    assert len(sort_third(entrada)) == len(entrada)


# Valores-limite (fronteiras) — R1

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento_permanece_inalterado():
    assert sort_third([42]) == [42]


def test_r1_dois_elementos_permanecem_inalterados():
    # Apenas o índice 0 é divisível por 3; com um único valor não há reordenação
    assert sort_third([7, 3]) == [7, 3]


def test_r1_tres_elementos_ja_ordenados_permanecem_inalterados():
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_tres_elementos_desordenados_ordena_apenas_indice_zero():
    # Somente o índice 0 é divisível por 3 dentro de [a, b, c]
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_r1_lista_com_valores_repetidos_nos_indices_divisiveis():
    entrada = [5, 1, 1, 5, 1, 1, 5]
    saida = sort_third(entrada)
    assert [saida[i] for i in range(0, 7, 3)] == [5, 5, 5]
    for i in (1, 2, 4, 5):
        assert saida[i] == entrada[i]


def test_r1_valores_negativos_sao_ordenados_corretamente():
    entrada = [3, 0, 0, -1, 0, 0, 2]
    saida = sort_third(entrada)
    assert [saida[i] for i in range(0, 7, 3)] == [-1, 2, 3]
    for i in (1, 2, 4, 5):
        assert saida[i] == entrada[i]
