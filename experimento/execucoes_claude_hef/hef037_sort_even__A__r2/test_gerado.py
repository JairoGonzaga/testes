import pytest
from alvo import sort_even


# R1 — Elementos em índices pares são ordenados entre si; ímpares permanecem inalterados.

def test_r1_exemplo_da_docstring_tres_elementos():
    # Exemplo 1 da docstring: índices pares (0, 2) = [1, 3] já estão ordenados.
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_da_docstring_quatro_elementos():
    # Exemplo 2 da docstring: índices pares (0, 2) = [5, 3] -> [3, 5]; ímpares (1, 3) = [6, 4] mantidos.
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_indices_impares_permanecem_identicos():
    entrada = [9, 10, 4, 20, 1, 30]
    saida = sort_even(entrada)
    # Índices ímpares (1, 3, 5) devem ser idênticos aos da entrada.
    assert saida[1] == entrada[1]
    assert saida[3] == entrada[3]
    assert saida[5] == entrada[5]


def test_r1_indices_pares_contem_mesmos_valores_ordenados():
    entrada = [9, 10, 4, 20, 1, 30]
    saida = sort_even(entrada)
    # Valores nos índices pares da entrada: [9, 4, 1] -> ordenados: [1, 4, 9].
    assert saida[0::2] == sorted(entrada[0::2])


def test_r1_tamanho_da_lista_preservado():
    entrada = [7, 3, 5, 1, 8]
    assert len(sort_even(entrada)) == len(entrada)


def test_r1_multiset_preservado():
    # Os valores de l' são os mesmos de l (apenas reordenados).
    entrada = [7, 3, 5, 1, 8, 2]
    assert sorted(sort_even(entrada)) == sorted(entrada)


def test_r1_lista_vazia():
    # Fronteira: sem índices pares nem ímpares.
    assert sort_even([]) == []


def test_r1_um_elemento():
    # Fronteira: único elemento está no índice 0 (par) e permanece igual.
    assert sort_even([42]) == [42]


def test_r1_dois_elementos_ja_ordenados_pares():
    # Fronteira: apenas índice par 0 é ordenado (um elemento); índice ímpar 1 inalterado.
    assert sort_even([4, 9]) == [4, 9]


def test_r1_dois_elementos_ordem_irrelevante_nos_pares():
    # Com apenas um índice par, não há o que reordenar.
    assert sort_even([9, 4]) == [9, 4]


def test_r1_lista_ja_ordenada_nos_pares_nao_muda():
    entrada = [1, 10, 2, 20, 3, 30]
    assert sort_even(entrada) == entrada


def test_r1_lista_ordenada_decrescente_nos_pares():
    entrada = [5, 0, 4, 0, 3, 0, 2]
    # Índices pares: [5, 4, 3, 2] -> [2, 3, 4, 5]; ímpares [0, 0, 0] mantidos.
    assert sort_even(entrada) == [2, 0, 3, 0, 4, 0, 5]


def test_r1_valores_repetidos_nos_pares():
    entrada = [3, 1, 3, 2, 1]
    # Índices pares: [3, 3, 1] -> [1, 3, 3]; ímpares [1, 2] mantidos.
    assert sort_even(entrada) == [1, 1, 3, 2, 3]


def test_r1_valores_negativos_e_zero():
    entrada = [-1, 5, 0, -7, 3, 2]
    # Índices pares: [-1, 0, 3] -> [-1, 0, 3]; ímpares [5, -7, 2] mantidos.
    assert sort_even(entrada) == [-1, 5, 0, -7, 3, 2]


def test_r1_valores_negativos_desordenados_nos_pares():
    entrada = [3, 5, -2, 1, 0, 9]
    # Índices pares: [3, -2, 0] -> [-2, 0, 3]; ímpares [5, 1, 9] mantidos.
    assert sort_even(entrada) == [-2, 5, 0, 1, 3, 9]


def test_r1_nao_modifica_lista_original():
    entrada = [5, 6, 3, 4]
    copia = list(entrada)
    sort_even(entrada)
    assert entrada == copia
